"""
Command-line interface for NinjaZipPy
"""

import sys
import logging
import argparse
from .core import NinjaZipPy, CompressionError, ExtractionError


def setup_logging(verbose: bool = False):
    """Setup logging configuration"""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
        ]
    )


def main():
    """Main command-line interface"""
    parser = argparse.ArgumentParser(
        description="NinjaZipPy - A Python utility for 7z archive operations",
        epilog="Examples:\n"
               "  %(prog)s zip files.7z file1.txt file2.txt\n"
               "  %(prog)s zip -d folder archive.7z /path/to/folder\n"
               "  %(prog)s unzip archive.7z /output/directory\n"
               "  %(prog)s list archive.7z\n"
               "  %(prog)s test archive.7z",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Enable verbose output')
    parser.add_argument('-p', '--password', type=str,
                       help='Password for encrypted archives')
    parser.add_argument('-l', '--level', type=int, default=5, choices=range(10),
                       help='Compression level (0-9, default: 5)')
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Zip command
    zip_parser = subparsers.add_parser('zip', help='Create 7z archive')
    zip_parser.add_argument('archive', help='Output archive path')
    zip_parser.add_argument('files', nargs='*', help='Files to compress')
    zip_parser.add_argument('-d', '--directory', help='Directory to compress')
    
    # Unzip command
    unzip_parser = subparsers.add_parser('unzip', help='Extract 7z archive')
    unzip_parser.add_argument('archive', help='Archive to extract')
    unzip_parser.add_argument('output', help='Output directory')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List archive contents')
    list_parser.add_argument('archive', help='Archive to list')
    
    # Test command
    test_parser = subparsers.add_parser('test', help='Test archive integrity')
    test_parser.add_argument('archive', help='Archive to test')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    setup_logging(args.verbose)
    
    try:
        ninja_zip = NinjaZipPy(password=args.password)
        
        if args.command == 'zip':
            if not args.files and not args.directory:
                print("Error: Must specify either files or directory to compress")
                return 1
            
            if args.directory:
                ninja_zip.compress_directory(args.directory, args.archive, args.level)
            else:
                ninja_zip.compress_files(args.files, args.archive, args.level)
            
            print(f"Successfully created archive: {args.archive}")
        
        elif args.command == 'unzip':
            ninja_zip.extract_archive(args.archive, args.output)
            print(f"Successfully extracted to: {args.output}")
        
        elif args.command == 'list':
            files = ninja_zip.list_archive(args.archive)
            print(f"Contents of {args.archive}:")
            print(f"{'Name':<40} {'Size':<12} {'Compressed':<12} {'Type'}")
            print("-" * 80)
            
            for file_info in files:
                file_type = "DIR" if file_info['is_dir'] else "FILE"
                file_size = file_info.get('file_size', 0)
                compressed_size = file_info.get('compressed_size', 0)
                
                print(f"{file_info['filename']:<40} "
                    f"{file_size:<12} "
                    f"{compressed_size:<12} "
                    f"{file_type}")
        
        elif args.command == 'test':
            if ninja_zip.test_archive(args.archive):
                print(f"Archive {args.archive} is valid")
                return 0
            else:
                print(f"Archive {args.archive} is invalid or corrupted")
                return 1
        
        return 0
        
    except (CompressionError, ExtractionError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nOperation cancelled by user", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())