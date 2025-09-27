"""
NinjaZipPy - A Python utility for 7z archive compression and extraction

This package provides a clean Python interface for 7z operations,
migrated from the bit7z C++ library using LLM assistance.
"""

__version__ = "1.0.0"
__author__ = "Agentic AI Intern"
__email__ = "intern@gridplex.digital"

from .core import (
    NinjaZipPy,
    NinjaZipPyError,
    CompressionError,
    ExtractionError,
)

__all__ = [
    'NinjaZipPy',
    'NinjaZipPyError', 
    'CompressionError',
    'ExtractionError',
]
