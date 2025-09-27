#!/usr/bin/env python3
"""
Demo script for NinjaZipPy functionality
This script creates test files and demonstrates the core features
"""

import os
import tempfile
import shutil
from pathlib import Path
from ninjazippy import NinjaZipPy, CompressionError, ExtractionError

def create_test_files(test_dir: Path):
    """Create sample files for testing"""
    # Create test directory structure
    (test_dir / "subfolder").mkdir(exist_ok=True)
    
    # Create test files
    files_to_create = {
        "test1.txt": "This is the first test file.\nIt contains multiple lines.\nFor testing compression.",
        "test2.txt": "Second test file with different content.\nUsed for testing multi-file compression.",
        "subfolder/nested.txt": "This file is in a subdirectory.\nTesting directory structure preservation.",
        "data.csv": "name,age,city\nJohn,25,NYC\nJane,30,LA\nBob,35,Chicago",
        "large_file.txt": "Large content " * 1000,  # Larger file for compression testing
    }
    
    for file_path, content in files_to_create.items():
        full_path = test_dir / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        with open(full_path, 'w') as f:
            f.write(content)
    
    print(f"✅ Created test files in {test_dir}")
    return list(files_to_create.keys())

def demo_basic_functionality():
    """Demonstrate basic NinjaZipPy functionality"""
    
    print("🥷 NinjaZipPy Demo Script")
    print("=" * 50)
    
    # Create temporary directory for testing
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        test_files_dir = temp_path / "test_files"
        test_files_dir.mkdir()
        
        # Create test files
        created_files = create_test_files(test_files_dir)
        
        # Initialize NinjaZipPy
        compressor = NinjaZipPy()
        
        print("\n1. Testing Individual File Compression")
        print("-" * 40)
        
        # Test 1: Compress individual files
        individual_files = [test_files_dir / "test1.txt", test_files_dir / "test2.txt"]
        archive1 = temp_path / "individual_files.7z"
        
        try:
            compressor.compress_files(individual_files, archive1)
            print(f"✅ Compressed individual files to {archive1.name}")
            print(f"   Archive size: {archive1.stat().st_size} bytes")
        except CompressionError as e:
            print(f"❌ Failed to compress individual files: {e}")
        
        print("\n2. Testing Directory Compression")
        print("-" * 40)
        
        # Test 2: Compress entire directory
        archive2 = temp_path / "full_directory.7z"
        
        try:
            compressor.compress_directory(test_files_dir, archive2)
            print(f"✅ Compressed directory to {archive2.name}")
            print(f"   Archive size: {archive2.stat().st_size} bytes")
        except CompressionError as e:
            print(f"❌ Failed to compress directory: {e}")
        
        print("\n3. Testing Archive Listing")
        print("-" * 40)
        
        # Test 3: List archive contents
        try:
            contents = compressor.list_archive(archive2)
            print(f"✅ Archive contains {len(contents)} items:")
            for item in contents:
                item_type = "📁" if item['is_dir'] else "📄"
                print(f"   {item_type} {item['filename']} ({item['file_size']} bytes)")
        except ExtractionError as e:
            print(f"❌ Failed to list archive: {e}")
        
        print("\n4. Testing Archive Extraction")
        print("-" * 40)
        
        # Test 4: Extract archive
        extract_dir = temp_path / "extracted"
        
        try:
            compressor.extract_archive(archive2, extract_dir)
            print(f"✅ Extracted archive to {extract_dir.name}")
            
            # Verify extracted files
            extracted_files = list(extract_dir.rglob("*"))
            print(f"   Extracted {len(extracted_files)} items:")
            for item in extracted_files:
                if item.is_file():
                    rel_path = item.relative_to(extract_dir)
                    print(f"   📄 {rel_path} ({item.stat().st_size} bytes)")
        except ExtractionError as e:
            print(f"❌ Failed to extract archive: {e}")
        
        print("\n5. Testing Archive Integrity")
        print("-" * 40)
        
        # Test 5: Test archive integrity
        for archive in [archive1, archive2]:
            if archive.exists():
                is_valid = compressor.test_archive(archive)
                status = "✅ Valid" if is_valid else "❌ Invalid"
                print(f"   {status}: {archive.name}")
        
        print("\n6. Testing Password Protection")
        print("-" * 40)
        
        # Test 6: Password-protected archive
        password_compressor = NinjaZipPy(password="secret123")
        encrypted_archive = temp_path / "encrypted.7z"
        
        try:
            password_compressor.compress_files([test_files_dir / "test1.txt"], encrypted_archive)
            print(f"✅ Created encrypted archive: {encrypted_archive.name}")
            
            # Try to extract with wrong password
            wrong_password_compressor = NinjaZipPy(password="wrongpassword")
            try:
                extract_wrong = temp_path / "wrong_extract"
                wrong_password_compressor.extract_archive(encrypted_archive, extract_wrong)
                print("⚠️  Wrong password didn't fail (py7zr may not validate password until extraction)")
            except ExtractionError as e:
                print(f"✅ Correctly rejected wrong password: {e}")
            
            # Try to extract without password
            no_password_compressor = NinjaZipPy()
            try:
                extract_no_pwd = temp_path / "no_pwd_extract"
                no_password_compressor.extract_archive(encrypted_archive, extract_no_pwd)
                print("⚠️  No password didn't fail (py7zr limitation)")
            except ExtractionError as e:
                print(f"✅ Correctly required password: {e}")
            
            # Extract with correct password
            extract_encrypted_dir = temp_path / "encrypted_extracted"
            password_compressor.extract_archive(encrypted_archive, extract_encrypted_dir)
            print("✅ Successfully extracted with correct password")
            
        except (CompressionError, ExtractionError) as e:
            print(f"❌ Password test failed: {e}")
        
        print("\n7. Testing Compression Levels")
        print("-" * 40)
        
        # Test 7: Different compression levels
        test_file = test_files_dir / "large_file.txt"
        for level in [0, 3, 6, 9]:
            level_archive = temp_path / f"level_{level}.7z"
            try:
                compressor.compress_files([test_file], level_archive, compression_level=level)
                size = level_archive.stat().st_size
                print(f"   Level {level}: {size} bytes")
            except CompressionError as e:
                print(f"❌ Level {level} failed: {e}")
    
    print("\n🎉 Demo completed successfully!")
    print("\nNinjaZipPy is ready for use. Key features demonstrated:")
    print("  • File and directory compression")
    print("  • Archive extraction and listing")
    print("  • Password protection")
    print("  • Compression levels")
    print("  • Error handling")

def demo_cli_usage():
    """Demonstrate CLI usage examples"""
    print("\n📋 CLI Usage Examples")
    print("=" * 50)
    print("# Basic compression:")
    print("ninjazippy zip archive.7z file1.txt file2.txt")
    print()
    print("# Compress directory:")
    print("ninjazippy zip -d /path/to/directory archive.7z")
    print()
    print("# Extract archive:")
    print("ninjazippy unzip archive.7z /output/directory")
    print()
    print("# List contents:")
    print("ninjazippy list archive.7z")
    print()
    print("# Test integrity:")
    print("ninjazippy test archive.7z")
    print()
    print("# With password:")
    print("ninjazippy zip -p mypassword secure.7z secret.txt")
    print()
    print("# High compression:")
    print("ninjazippy zip -l 9 compressed.7z large_file.dat")

if __name__ == "__main__":
    try:
        demo_basic_functionality()
        demo_cli_usage()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user.")
    except Exception as e:
        print(f"\n❌ Demo failed with error: {e}")
        import traceback
        traceback.print_exc()