"""
Core functionality for NinjaZipPy
"""

import os
import logging
from pathlib import Path
from typing import List, Optional, Union, Dict, Any
import py7zr


class NinjaZipPyError(Exception):
    """Base exception for NinjaZipPy operations"""
    pass


class CompressionError(NinjaZipPyError):
    """Exception raised during compression operations"""
    pass


class ExtractionError(NinjaZipPyError):
    """Exception raised during extraction operations"""
    pass


class NinjaZipPy:
    """
    Main class providing 7z compression and extraction functionality.
    
    This class is inspired by the bit7z library's BitFileCompressor and 
    BitFileExtractor classes, providing a unified interface for 7z operations.
    """
    
    def __init__(self, password: Optional[str] = None):
        """
        Initialize NinjaZipPy instance.
        
        Args:
            password: Optional password for encrypted archives
        """
        self.password = password
        self.logger = logging.getLogger(__name__)
        
    def compress_files(self, 
                      files: List[Union[str, Path]], 
                      archive_path: Union[str, Path],
                      compression_level: int = 5) -> None:
        """
        Compress a list of files into a 7z archive.
        
        Args:
            files: List of file paths to compress
            archive_path: Output archive path
            compression_level: Compression level (0-9, default: 5)
            
        Raises:
            CompressionError: If compression fails
        """
        try:
            archive_path = Path(archive_path)
            
            # Ensure output directory exists
            archive_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Create compression filters based on level
            filters = self._get_compression_filters(compression_level)
            
            with py7zr.SevenZipFile(archive_path, 'w', 
                                   password=self.password,
                                   filters=filters) as archive:
                
                for file_path in files:
                    file_path = Path(file_path)
                    if not file_path.exists():
                        raise CompressionError(f"File not found: {file_path}")
                    
                    if file_path.is_file():
                        # Add file with its name as the archive path
                        archive.write(file_path, file_path.name)
                        self.logger.info(f"Added file: {file_path}")
                    elif file_path.is_dir():
                        # Add entire directory
                        self._add_directory_to_archive(archive, file_path)
                        self.logger.info(f"Added directory: {file_path}")
                        
            self.logger.info(f"Successfully created archive: {archive_path}")
            
        except Exception as e:
            raise CompressionError(f"Failed to compress files: {str(e)}") from e
    
    def compress_directory(self, 
                          directory_path: Union[str, Path],
                          archive_path: Union[str, Path],
                          compression_level: int = 5) -> None:
        """
        Compress an entire directory into a 7z archive.
        
        Args:
            directory_path: Directory to compress
            archive_path: Output archive path
            compression_level: Compression level (0-9, default: 5)
            
        Raises:
            CompressionError: If compression fails
        """
        try:
            directory_path = Path(directory_path)
            archive_path = Path(archive_path)
            
            if not directory_path.exists() or not directory_path.is_dir():
                raise CompressionError(f"Directory not found: {directory_path}")
            
            # Ensure output directory exists
            archive_path.parent.mkdir(parents=True, exist_ok=True)
            
            filters = self._get_compression_filters(compression_level)
            
            with py7zr.SevenZipFile(archive_path, 'w', 
                                   password=self.password,
                                   filters=filters) as archive:
                
                self._add_directory_to_archive(archive, directory_path, include_root=True)
                
            self.logger.info(f"Successfully compressed directory {directory_path} to {archive_path}")
            
        except Exception as e:
            raise CompressionError(f"Failed to compress directory: {str(e)}") from e
    
    def extract_archive(self, 
                       archive_path: Union[str, Path],
                       output_dir: Union[str, Path]) -> None:
        """
        Extract a 7z archive to a directory.
        
        Args:
            archive_path: Path to the 7z archive
            output_dir: Directory to extract files to
            
        Raises:
            ExtractionError: If extraction fails
        """
        try:
            archive_path = Path(archive_path)
            output_dir = Path(output_dir)
            
            if not archive_path.exists():
                raise ExtractionError(f"Archive not found: {archive_path}")
            
            # Create output directory if it doesn't exist
            output_dir.mkdir(parents=True, exist_ok=True)
            
            with py7zr.SevenZipFile(archive_path, 'r', password=self.password) as archive:
                archive.extractall(path=output_dir)
                
            self.logger.info(f"Successfully extracted {archive_path} to {output_dir}")
            
        except py7zr.Bad7zFile as e:
            raise ExtractionError(f"Invalid 7z archive: {str(e)}") from e
        except py7zr.PasswordRequired as e:
            raise ExtractionError("Password required for encrypted archive") from e
        except Exception as e:
            raise ExtractionError(f"Failed to extract archive: {str(e)}") from e
    
    def list_archive(self, archive_path: Union[str, Path]) -> List[Dict[str, Any]]:
        """
        List contents of a 7z archive.
        
        Args:
            archive_path: Path to the 7z archive
            
        Returns:
            List of dictionaries containing file information
            
        Raises:
            ExtractionError: If listing fails
        """
        try:
            archive_path = Path(archive_path)
            
            if not archive_path.exists():
                raise ExtractionError(f"Archive not found: {archive_path}")
            
            with py7zr.SevenZipFile(archive_path, 'r', password=self.password) as archive:
                file_list = []
                for info in archive.list():
                    # Check if it's a directory by checking if filename ends with /
                    is_directory = info.filename.endswith('/')
                    
                    # Safely get attributes with defaults
                    file_size = getattr(info, 'uncompressed', None)
                    if file_size is None:
                        file_size = 0
                    
                    compressed_size = getattr(info, 'compressed', None)
                    if compressed_size is None:
                        compressed_size = 0
                    
                    crc_value = getattr(info, 'crc32', None)
                    if crc_value is None:
                        crc_value = 0
                    
                    file_info = {
                        'filename': info.filename,
                        'is_dir': is_directory,
                        'file_size': file_size,
                        'compressed_size': compressed_size,
                        'crc': crc_value,
                    }
                    file_list.append(file_info)
                
                return file_list
                
        except py7zr.Bad7zFile as e:
            raise ExtractionError(f"Invalid 7z archive: {str(e)}") from e
        except py7zr.PasswordRequired as e:
            raise ExtractionError("Password required for encrypted archive") from e
        except Exception as e:
            raise ExtractionError(f"Failed to list archive contents: {str(e)}") from e
    
    def test_archive(self, archive_path: Union[str, Path]) -> bool:
        """
        Test the integrity of a 7z archive.
        
        Args:
            archive_path: Path to the 7z archive
            
        Returns:
            True if archive is valid, False otherwise
        """
        try:
            archive_path = Path(archive_path)
            
            if not archive_path.exists():
                return False
            
            with py7zr.SevenZipFile(archive_path, 'r', password=self.password) as archive:
                # Try to read the archive information
                archive.list()
                return True
                
        except Exception as e:
            self.logger.warning(f"Archive test failed: {str(e)}")
            return False
    
    def _get_compression_filters(self, level: int) -> List[Dict[str, Any]]:
        """
        Get compression filters based on compression level.
        
        Args:
            level: Compression level (0-9)
            
        Returns:
            List of compression filters
        """
        # Map compression levels to py7zr settings
        if level == 0:
            return [{"id": py7zr.FILTER_COPY}]
        elif level <= 3:
            return [{"id": py7zr.FILTER_LZMA2, "preset": level}]
        elif level <= 6:
            return [{"id": py7zr.FILTER_LZMA2, "preset": level}]
        else:
            return [{"id": py7zr.FILTER_LZMA2, "preset": 9}]
    
    def _add_directory_to_archive(self, archive, directory_path: Path, include_root: bool = False):
        """
        Recursively add directory contents to archive.
        
        Args:
            archive: py7zr archive object
            directory_path: Directory to add
            include_root: Whether to include the root directory name
        """
        for root, dirs, files in os.walk(directory_path):
            root_path = Path(root)
            
            # Calculate relative path
            if include_root:
                relative_root = root_path.relative_to(directory_path.parent)
            else:
                if root_path == directory_path:
                    relative_root = Path('.')
                else:
                    relative_root = root_path.relative_to(directory_path)
            
            # Add files
            for file in files:
                file_path = root_path / file
                if relative_root == Path('.'):
                    archive_path = file
                else:
                    archive_path = str(relative_root / file)
                
                archive.write(file_path, archive_path)