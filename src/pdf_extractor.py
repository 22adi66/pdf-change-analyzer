"""
PDF Text Extraction Module

This module provides functionality to extract text content from PDF files
for comparison and analysis purposes.
"""

import PyPDF2
import pdfplumber
import os
from typing import Dict, List, Tuple
import re


class PDFExtractor:
    """Class to handle PDF text extraction operations."""
    
    def __init__(self, use_pdfplumber: bool = True):
        self.supported_extensions = ['.pdf']
        self.use_pdfplumber = use_pdfplumber
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """
        Extract all text content from a PDF file.
        
        Args:
            pdf_path (str): Path to the PDF file
            
        Returns:
            str: Extracted text content
        """
        if self.use_pdfplumber:
            return self._extract_with_pdfplumber(pdf_path)
        else:
            return self._extract_with_pypdf2(pdf_path)
    
    def _extract_with_pdfplumber(self, pdf_path: str) -> str:
        """Extract text using pdfplumber library."""
        try:
            print(f"    Processing {os.path.basename(pdf_path)} with pdfplumber...")
            text = ""
            
            with pdfplumber.open(pdf_path) as pdf:
                total_pages = len(pdf.pages)
                print(f"    Found {total_pages} pages")
                
                for page_num, page in enumerate(pdf.pages):
                    if page_num % 10 == 0:  # Progress indicator
                        print(f"    Processing page {page_num + 1}/{total_pages}")
                    
                    try:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
                    except Exception as page_error:
                        print(f"    Warning: Could not extract text from page {page_num + 1}: {str(page_error)}")
                        continue
                
                print(f"    Extracted {len(text)} characters")
                return text.strip()
        except Exception as e:
            print(f"Error extracting text from {pdf_path} with pdfplumber: {str(e)}")
            print("Falling back to PyPDF2...")
            return self._extract_with_pypdf2(pdf_path)
    
    def _extract_with_pypdf2(self, pdf_path: str) -> str:
        """Extract text using PyPDF2 library."""
        try:
            print(f"    Processing {os.path.basename(pdf_path)} with PyPDF2...")
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                total_pages = len(pdf_reader.pages)
                print(f"    Found {total_pages} pages")
                
                for page_num in range(total_pages):
                    if page_num % 10 == 0:  # Progress indicator
                        print(f"    Processing page {page_num + 1}/{total_pages}")
                    
                    try:
                        page = pdf_reader.pages[page_num]
                        page_text = page.extract_text()
                        text += page_text + "\n"
                    except Exception as page_error:
                        print(f"    Warning: Could not extract text from page {page_num + 1}: {str(page_error)}")
                        continue
                
                print(f"    Extracted {len(text)} characters")
                return text.strip()
        except Exception as e:
            print(f"Error extracting text from {pdf_path}: {str(e)}")
            return ""
    
    def extract_text_by_pages(self, pdf_path: str) -> List[str]:
        """
        Extract text content from PDF file page by page.
        
        Args:
            pdf_path (str): Path to the PDF file
            
        Returns:
            List[str]: List of text content for each page
        """
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                pages_text = []
                
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    page_text = page.extract_text()
                    pages_text.append(page_text)
                
                return pages_text
        except Exception as e:
            print(f"Error extracting text from {pdf_path}: {str(e)}")
            return []
    
    def normalize_text(self, text: str) -> str:
        """
        Normalize text for better comparison by removing extra whitespace
        and standardizing line breaks.
        
        Args:
            text (str): Raw text to normalize
            
        Returns:
            str: Normalized text
        """
        # Replace multiple whitespace with single space
        text = re.sub(r'\s+', ' ', text)
        # Remove leading/trailing whitespace
        text = text.strip()
        # Split into lines and rejoin to standardize line breaks
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        return '\n'.join(lines)
    
    def get_pdf_metadata(self, pdf_path: str) -> Dict:
        """
        Extract metadata from PDF file.
        
        Args:
            pdf_path (str): Path to the PDF file
            
        Returns:
            Dict: Dictionary containing PDF metadata
        """
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                metadata = {
                    'filename': os.path.basename(pdf_path),
                    'num_pages': len(pdf_reader.pages),
                    'file_size': os.path.getsize(pdf_path)
                }
                
                # Add PDF metadata if available
                if pdf_reader.metadata:
                    for key, value in pdf_reader.metadata.items():
                        metadata[key] = str(value) if value else ""
                
                return metadata
        except Exception as e:
            print(f"Error extracting metadata from {pdf_path}: {str(e)}")
            return {'filename': os.path.basename(pdf_path), 'error': str(e)}


def parse_version_from_filename(filename: str) -> Tuple[int, int, int]:
    """
    Parse version number from filename.
    
    Args:
        filename (str): PDF filename
        
    Returns:
        Tuple[int, int, int]: Version tuple (major, minor, patch)
    """
    # Extract version pattern like "1-0-0" or "2-0-4"
    version_match = re.search(r'(\d+)-(\d+)-(\d+)', filename)
    if version_match:
        return (int(version_match.group(1)), 
                int(version_match.group(2)), 
                int(version_match.group(3)))
    return (0, 0, 0)


if __name__ == "__main__":
    # Test the extractor
    extractor = PDFExtractor()
    test_file = "inputs/XXyyyy-yyyy-study-design-1-0-0(english).pdf"
    
    if os.path.exists(test_file):
        text = extractor.extract_text_from_pdf(test_file)
        print(f"Extracted {len(text)} characters from {test_file}")
        print("First 200 characters:")
        print(text[:200])
    else:
        print(f"Test file {test_file} not found")