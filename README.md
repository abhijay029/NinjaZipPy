# NinjaZipPy

A Python utility for 7z archive compression and extraction, migrated from the [bit7z C++ library](https://github.com/rikyoz/bit7z) using LLM assistance.

## Features

- **Compression**: Create 7z archives from files and directories
- **Extraction**: Extract 7z archives to directories  
- **Archive Management**: List contents and test archive integrity
- **Password Support**: Handle encrypted archives
- **Command-line Interface**: Easy-to-use CLI tool
- **Python API**: Clean programmatic interface

## Requirements

- Python 3.8 or higher
- py7zr library for 7z operations

## Installation

### From Source (Development)

```bash
# Clone the repository
git clone https://github.com/your-username/NinjaZipPy.git
cd NinjaZipPy

# Install in development mode
pip install -e .

# Or install dependencies directly
pip install -r requirements.txt
```

### Using pip (when published)

```bash
pip install ninja-zip-py
```

## Usage

### Command Line Interface

#### Basic Operations

```bash
# Compress files into a 7z archive
ninjazippy zip archive.7z file1.txt file2.txt file3.txt

# Compress a directory
ninjazippy zip -d /path/to/directory archive.7z

# Extract an archive
ninjazippy unzip archive.7z /output/directory

# List archive contents
ninjazippy list archive.7z

# Test archive integrity
ninjazippy test archive.7z
```

#### Advanced Options

```bash
# Create encrypted archive
ninjazippy zip -p mypassword secure.7z sensitive_file.txt

# Set compression level (0-9)
ninjazippy zip -l 9 high_compression.7z large_file.txt

# Verbose output
ninjazippy -v zip archive.7z files/
```

### Python API

```python
from ninjazippy import NinjaZipPy, CompressionError, ExtractionError

# Initialize
compressor = NinjaZipPy()

# Compress files
try:
    compressor.compress_files(
        ['file1.txt', 'file2.txt'], 
        'output.7z', 
        compression_level=7
    )
except CompressionError as e:
    print(f"Compression failed: {e}")

# Compress directory
try:
    compressor.compress_directory('/path/to/dir', 'directory.7z')
except CompressionError as e:
    print(f"Directory compression failed: {e}")

# Extract archive
try:
    compressor.extract_archive('archive.7z', '/output/path')
except ExtractionError as e:
    print(f"Extraction failed: {e}")

# Work with encrypted archives
secure_compressor = NinjaZipPy(password="mypassword")
secure_compressor.compress_files(['secret.txt'], 'encrypted.7z')

# List archive contents
file_list = compressor.list_archive('archive.7z')
for file_info in file_list:
    print(f"{file_info['filename']} - {file_info['file_size']} bytes")

# Test archive
is_valid = compressor.test_archive('archive.7z')
print(f"Archive is {'valid' if is_valid else 'invalid'}")
```

## Migration from bit7z

This library was migrated from the C++ [bit7z library](https://github.com/rikyoz/bit7z) with the following design choices:

### Key Mapping

| bit7z C++ Class | NinjaZipPy Equivalent | Purpose |
|---|---|---|
| `BitFileCompressor` | `NinjaZipPy.compress_files()` | File compression |
| `BitFileExtractor` | `NinjaZipPy.extract_archive()` | Archive extraction |
| `BitArchiveReader` | `NinjaZipPy.list_archive()` | Archive metadata |
| `BitArchiveWriter` | `NinjaZipPy.compress_directory()` | Directory compression |

### Design Decisions Made During Migration

1. **Unified Interface**: Instead of separate compressor/extractor classes, NinjaZipPy provides a single class with multiple methods
2. **Pure Python**: Uses py7zr instead of 7-Zip DLLs for better cross-platform compatibility
3. **Exception Handling**: Custom exception hierarchy for better error handling
4. **CLI Integration**: Built-in command-line interface for terminal usage
5. **Type Hints**: Full type annotation support for better IDE integration

### LLM-Assisted Migration Process

The migration leveraged LLMs in the following ways:

1. **Code Analysis**: Understanding bit7z class structure and functionality
2. **API Design**: Creating Pythonic equivalents of C++ interfaces  
3. **Error Handling**: Translating C++ exceptions to Python exception hierarchy
4. **Documentation**: Generating comprehensive docstrings and usage examples
5. **CLI Design**: Creating argument parsing and user-friendly command interface

## Testing

```bash
# Run basic functionality tests
python demo_test.py

# Test the CLI
ninjazippy zip test.7z README.md
ninjazippy list test.7z
ninjazippy unzip test.7z test_output/
ninjazippy test test.7z
```

## Examples

### Creating Different Archive Types

```python
from ninjazippy import NinjaZipPy

compressor = NinjaZipPy()

# Single file
compressor.compress_files(['document.pdf'], 'document.7z')

# Multiple files with custom compression
compressor.compress_files(
    ['img1.jpg', 'img2.png', 'data.csv'], 
    'media_files.7z',
    compression_level=9
)

# Entire directory structure
compressor.compress_directory('/home/user/projects', 'backup.7z')
```

### Batch Processing

```python
import os
from pathlib import Path
from ninjazippy import NinjaZipPy

compressor = NinjaZipPy()

# Batch compress all directories in a folder
source_dir = Path('/data/folders')
for folder in source_dir.iterdir():
    if folder.is_dir():
        archive_name = f"{folder.name}_backup.7z"
        compressor.compress_directory(folder, archive_name)
        print(f"Archived {folder.name}")
```

## Limitations

- Only supports 7z format (as per assignment requirements)
- Some advanced bit7z features not implemented (e.g., solid archives, multi-volume)
- Password encryption uses py7zr's implementation (may differ from 7-Zip's)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the Mozilla Public License v2.0 - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Original [bit7z library](https://github.com/rikyoz/bit7z) by rikyoz
- [py7zr library](https://github.com/miurahr/py7zr) for 7z support in Python
- Gridplex Digital for the migration assignment

---

*Built with LLM assistance for the Agentic AI Internship at Gridplex Digital*
