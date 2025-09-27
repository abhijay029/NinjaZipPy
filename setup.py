#!/usr/bin/env python3
"""
Setup script for NinjaZipPy
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the contents of README file with explicit UTF-8 encoding
this_directory = Path(__file__).parent

try:
    with open(this_directory / "README.md", "r", encoding="utf-8") as f:
        long_description = f.read()
except FileNotFoundError:
    long_description = "A Python utility for 7z archive compression and extraction, migrated from bit7z C++ library"

setup(
    name="ninja-zip-py",
    version="1.0.0",
    author="Agentic AI Intern",
    author_email="intern@gridplex.digital",
    description="A Python utility for 7z archive compression and extraction, migrated from bit7z C++ library",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/NinjaZipPy",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: Mozilla Public License 2.0 (MPL 2.0)",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Archiving :: Compression",
        "Topic :: Utilities",
    ],
    python_requires=">=3.8",
    install_requires=[
        "py7zr>=0.20.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "ninjazippy=ninjazippy.cli:main",
        ],
    },
    keywords="7z compression extraction archive zip",
    project_urls={
        "Bug Reports": "https://github.com/your-username/NinjaZipPy/issues",
        "Source": "https://github.com/your-username/NinjaZipPy",
        "Documentation": "https://github.com/your-username/NinjaZipPy/wiki",
    },
)
