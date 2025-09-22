"""
Simple PDF Analyzer - Robust Version

A simplified version of the PDF analyzer that handles problematic PDFs
by extracting smaller samples and comparing them.
"""

import os
import sys
from typing import List, Dict, Tuple
import re
from datetime import datetime

try:
    import PyPDF2
    PYPDF2_AVAILABLE = True
except ImportError:
    PYPDF2_AVAILABLE = False
    print("Warning: PyPDF2 not available. Installing it...")
    os.system("pip install PyPDF2")
    try:
        import PyPDF2
        PYPDF2_AVAILABLE = True
    except ImportError:
        print("Error: Could not install PyPDF2. Please install manually.")
        sys.exit(1)

# Import our custom modules
from pdf_extractor import PDFExtractor, parse_version_from_filename
from diff_detector import DocumentComparator, Change
from excel_generator import ExcelReportGenerator


class SimplePDFAnalyzer:
    """Simplified PDF analyzer with robust error handling."""
    
    def __init__(self, input_folder: str = "inputs", output_folder: str = "output"):
        """Initialize the simplified analyzer."""
        self.input_folder = input_folder
        self.output_folder = output_folder
        self.pdf_extractor = PDFExtractor()
        self.comparator = DocumentComparator()
        self.report_generator = ExcelReportGenerator()
        
        # Ensure output folder exists
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
    
    def extract_full_text(self, pdf_path: str) -> str:
        """
        Extract text from ALL pages of a PDF file.
        
        Args:
            pdf_path (str): Path to PDF file
            
        Returns:
            str: Extracted text from entire document
        """
        try:
            print(f"    Processing ALL pages from {os.path.basename(pdf_path)}...")
            
            if not PYPDF2_AVAILABLE:
                print("    Error: PyPDF2 not available for full text extraction")
                return ""
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)
                
                print(f"    Total pages: {total_pages} - processing all pages")
                
                text = ""
                for page_num in range(total_pages):
                    try:
                        page = pdf_reader.pages[page_num]
                        page_text = page.extract_text()
                        text += page_text + "\n"
                        
                        # Progress indicator every 25 pages
                        if (page_num + 1) % 25 == 0 or page_num == total_pages - 1:
                            print(f"    Processed {page_num + 1}/{total_pages} pages")
                            
                    except Exception as page_error:
                        print(f"    Warning: Could not extract text from page {page_num + 1}: {str(page_error)}")
                        continue
                
                print(f"    Extracted {len(text)} characters from {total_pages} pages")
                return text.strip()
                
        except Exception as e:
            print(f"    Error extracting text from {pdf_path}: {str(e)}")
            return ""

    def extract_sample_text(self, pdf_path: str, max_pages: int = 10) -> str:
        """
        Extract text from a limited number of pages to avoid timeouts.
        
        Args:
            pdf_path (str): Path to PDF file
            max_pages (int): Maximum number of pages to process
            
        Returns:
            str: Extracted text sample
        """
        try:
            print(f"    Extracting sample from {os.path.basename(pdf_path)} (max {max_pages} pages)...")
            
            if not PYPDF2_AVAILABLE:
                print("    Error: PyPDF2 not available for text extraction")
                return ""
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)
                pages_to_process = min(max_pages, total_pages)
                
                print(f"    Total pages: {total_pages}, processing: {pages_to_process}")
                
                text = ""
                for page_num in range(pages_to_process):
                    try:
                        page = pdf_reader.pages[page_num]
                        page_text = page.extract_text()
                        text += page_text + "\n"
                        
                        if page_num % 5 == 0:
                            print(f"    Processed page {page_num + 1}/{pages_to_process}")
                            
                    except Exception as page_error:
                        print(f"    Warning: Could not extract text from page {page_num + 1}: {str(page_error)}")
                        continue
                
                # If we only processed a sample, add a note
                if pages_to_process < total_pages:
                    text += f"\n[NOTE: This is a sample from the first {pages_to_process} of {total_pages} pages]\n"
                
                print(f"    Extracted {len(text)} characters")
                return text.strip()
                
        except Exception as e:
            print(f"    Error extracting text from {pdf_path}: {str(e)}")
            return ""
    
    def find_pdf_files(self) -> List[str]:
        """Find all PDF files in the input folder."""
        pdf_files = []
        
        if not os.path.exists(self.input_folder):
            print(f"Error: Input folder '{self.input_folder}' does not exist.")
            return pdf_files
        
        for filename in os.listdir(self.input_folder):
            if filename.lower().endswith('.pdf'):
                pdf_files.append(os.path.join(self.input_folder, filename))
        
        return pdf_files
    
    def sort_files_by_version(self, pdf_files: List[str]) -> List[Tuple[str, Tuple[int, int, int]]]:
        """Sort PDF files by their version numbers."""
        files_with_versions = []
        
        for filepath in pdf_files:
            filename = os.path.basename(filepath)
            version = parse_version_from_filename(filename)
            files_with_versions.append((filepath, version))
        
        # Sort by version tuple (major, minor, patch)
        files_with_versions.sort(key=lambda x: x[1])
        
        return files_with_versions
    
    def extract_version_name(self, filepath: str) -> str:
        """Extract a clean version name from filepath."""
        filename = os.path.basename(filepath)
        version = parse_version_from_filename(filename)
        return f"v{version[0]}.{version[1]}.{version[2]}"
    
    def analyze_changes(self, max_pages_per_file: int = None) -> Dict[str, List[Change]]:
        """
        Analyze changes between PDF versions.
        
        Args:
            max_pages_per_file (int): Maximum pages to process per file (None for all pages)
            
        Returns:
            Dict[str, List[Change]]: Dictionary mapping version transitions to changes
        """
        pdf_files = self.find_pdf_files()
        
        if len(pdf_files) < 2:
            print(f"Error: Need at least 2 PDF files for comparison. Found {len(pdf_files)} files.")
            return {}
        
        # Sort files by version
        sorted_files = self.sort_files_by_version(pdf_files)
        
        print(f"Found {len(sorted_files)} PDF files:")
        for filepath, version in sorted_files:
            print(f"  - {os.path.basename(filepath)} (v{version[0]}.{version[1]}.{version[2]})")
        
        all_changes = {}
        
        # Compare each consecutive pair of versions
        for i in range(len(sorted_files) - 1):
            current_file, current_version = sorted_files[i]
            next_file, next_version = sorted_files[i + 1]
            
            current_version_name = self.extract_version_name(current_file)
            next_version_name = self.extract_version_name(next_file)
            
            print(f"\nComparing {current_version_name} → {next_version_name}")
            
            # Extract text samples from both files
            print("  Extracting text from PDFs...")
            if max_pages_per_file is None:
                print("    Processing ALL pages from each PDF...")
                current_text = self.extract_full_text(current_file)
                next_text = self.extract_full_text(next_file)
            else:
                print(f"    Processing maximum {max_pages_per_file} pages from each PDF...")
                current_text = self.extract_sample_text(current_file, max_pages_per_file)
                next_text = self.extract_sample_text(next_file, max_pages_per_file)
            
            if not current_text or not next_text:
                print(f"  Warning: Could not extract text from one or both files")
                continue
            
            # Normalize text for better comparison
            current_text = self.pdf_extractor.normalize_text(current_text)
            next_text = self.pdf_extractor.normalize_text(next_text)
            
            # Compare documents
            print("  Analyzing differences...")
            changes = self.comparator.compare_documents(
                current_text, next_text, 
                current_version_name, next_version_name
            )
            
            transition_key = f"{current_version_name} → {next_version_name}"
            all_changes[transition_key] = changes
            
            print(f"  Found {len(changes)} changes")
            
            # Show summary of change types
            change_summary = self.comparator.get_change_summary(changes)
            for change_type, count in change_summary.items():
                if count > 0:
                    print(f"    {change_type}: {count}")
        
        return all_changes
    
    def generate_report(self, all_changes: Dict[str, List[Change]]) -> str:
        """Generate Excel report with all changes."""
        # Generate timestamp for unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = os.path.join(self.output_folder, f"pdf_changes_report_{timestamp}.xlsx")
        
        print(f"\nGenerating Excel report...")
        report_path = self.report_generator.generate_change_report(all_changes, output_file)
        
        return report_path
    
    def run_analysis(self, max_pages_per_file: int = None) -> str:
        """
        Run the complete PDF analysis workflow.
        
        Args:
            max_pages_per_file (int): Maximum pages to process per file (None for all pages)
            
        Returns:
            str: Path to generated report file
        """
        print("=" * 60)
        if max_pages_per_file is None:
            print("PDF Document Change Analysis (FULL ANALYSIS)")
            print("=" * 60)
            print("Processing ALL pages from each PDF file for complete analysis")
        else:
            print("PDF Document Change Analysis (Simplified)")
            print("=" * 60)
            print(f"Processing maximum {max_pages_per_file} pages per PDF file for faster analysis")
        print("=" * 60)
        
        # Analyze changes
        all_changes = self.analyze_changes(max_pages_per_file)
        
        if not all_changes:
            print("No changes detected or analysis failed.")
            return ""
        
        # Calculate total changes
        total_changes = sum(len(changes) for changes in all_changes.values())
        print(f"\n" + "=" * 60)
        print(f"ANALYSIS COMPLETE")
        print(f"Total version transitions analyzed: {len(all_changes)}")
        print(f"Total changes detected: {total_changes}")
        print("=" * 60)
        
        # Generate report
        report_path = self.generate_report(all_changes)
        
        print(f"\nAnalysis complete! Report saved to: {report_path}")
        
        return report_path


def main():
    """Main function to run the simplified PDF analyzer."""
    # Configuration
    input_folder = "inputs"
    output_folder = "output"
    max_pages = 10  # Process only first 10 pages of each PDF for speed
    
    # Create analyzer instance
    analyzer = SimplePDFAnalyzer(input_folder, output_folder)
    
    try:
        # Run analysis
        report_path = analyzer.run_analysis(max_pages)
        
        if report_path:
            print(f"\n✅ Success! Excel report generated: {report_path}")
            print("\nThe report contains:")
            print("  📊 Summary - High-level statistics")
            print("  📝 Detailed Changes - All changes with context")
            print("  🔄 Version Matrix - Change counts between versions")
            print("  📈 Statistics - Analysis and trends")
            print("\n⚠️  Note: This analysis used a sample of pages from each PDF for faster processing.")
        else:
            print("\n❌ Analysis failed. Please check the error messages above.")
            
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()