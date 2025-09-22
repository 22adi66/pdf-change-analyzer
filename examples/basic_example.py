#!/usr/bin/env python3
"""
Basic PDF Change Analyzer Example

This example demonstrates the simplest way to use the PDF Change Analyzer
to compare PDF documents and generate an Excel report.
"""

import sys
import os
from pathlib import Path

# Add the src directory to the Python path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from simple_pdf_analyzer import SimplePDFAnalyzer

def main():
    """
    Basic example of PDF analysis
    """
    print("PDF Change Analyzer - Basic Example")
    print("=" * 40)
    
    # Initialize the analyzer
    analyzer = SimplePDFAnalyzer()
    
    # Define PDF files to analyze
    # Note: Update these paths to point to your actual PDF files
    pdf_files = [
        "../inputs/XXyyyy-yyyy-study-design-1-0-0(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-2-0-4(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-3-0-21(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-4-0-0(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-4-0-1(english).pdf"
    ]
    
    # Check if files exist
    existing_files = []
    for file_path in pdf_files:
        if os.path.exists(file_path):
            existing_files.append(file_path)
            print(f"✓ Found: {os.path.basename(file_path)}")
        else:
            print(f"✗ Missing: {file_path}")
    
    if len(existing_files) < 2:
        print("\nError: Need at least 2 PDF files to compare.")
        print("Please place your PDF files in the inputs/ folder and update the file paths.")
        return
    
    print(f"\nAnalyzing {len(existing_files)} PDF files...")
    
    try:
        # Perform quick analysis (first 5 pages)
        print("\nRunning quick analysis (5 pages per document)...")
        output_path = analyzer.analyze_pdfs(
            existing_files, 
            max_pages=5,  # Quick analysis
            output_path="examples/output/basic_analysis_report.xlsx"
        )
        
        print(f"\n✓ Analysis complete!")
        print(f"📊 Report saved to: {output_path}")
        print("\nThe Excel report contains 6 sheets:")
        print("  1. Summary - Overview of all changes")
        print("  2. Document Info - File details and statistics")
        print("  3. All Changes - Complete list of changes")
        print("  4. Detailed Changes - In-depth change analysis")
        print("  5. Change Descriptions - Human-readable explanations")
        print("  6. Category Analysis - Statistical breakdown")
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {e}")
        print("Please check that your PDF files are valid and readable.")

if __name__ == "__main__":
    # Create output directory if it doesn't exist
    os.makedirs("examples/output", exist_ok=True)
    
    main()