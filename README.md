# PDF Merger

This project provides simple scripts to extract bookmarks (table of contents) from PDF files and merge multiple PDFs into a single document with preserved bookmarks.

> **Warning:** This project is experimental, not stable, and is a work in progress. Use at your own risk!

## Features

- **Extract Bookmarks:** Automatically detects headers in PDFs and adds them as bookmarks.
- **Merge PDFs:** Combines multiple PDFs into one, preserving bookmarks for easy navigation.

## Usage

1. **Extract Bookmarks**
   - Place your PDFs in `pdfs/SNS/`.
   - Run `book_from_head.py` to process all PDFs in the folder and save versions with bookmarks to `pdfs/SNS/WB/`.

2. **Merge PDFs**
   - Run `merge.py` in the `pdfs/SNS/WB/` directory to merge all processed PDFs into `combined.pdf`.

## Requirements

- Python 3.13+
- [PyMuPDF](https://pymupdf.readthedocs.io/) (`pymupdf`)
- [PyPDF](https://pypdf.readthedocs.io/) (`pypdf`)
- [NumPy](https://numpy.org/)