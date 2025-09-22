#!/usr/bin/env python3
"""
Batch Processing Example

This example shows how to process multiple sets of PDFs in batch,
useful for analyzing different document series or projects.
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# Add the src directory to the Python path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from simple_pdf_analyzer import SimplePDFAnalyzer

def process_document_batch(batch_name, file_patterns, max_pages=None):
    """
    Process a batch of documents with similar patterns
    
    Args:
        batch_name (str): Name for this batch of documents
        file_patterns (list): List of file path patterns
        max_pages (int): Maximum pages to analyze per document
    """
    print(f"\n{'='*60}")
    print(f"Processing Batch: {batch_name}")
    print(f"{'='*60}")
    
    analyzer = SimplePDFAnalyzer()
    
    # Find actual files that match the patterns
    existing_files = []
    for pattern in file_patterns:
        if os.path.exists(pattern):
            existing_files.append(pattern)
            print(f"✓ Found: {os.path.basename(pattern)}")
        else:
            print(f"✗ Missing: {pattern}")
    
    if len(existing_files) < 2:
        print(f"⚠️  Skipping {batch_name}: Need at least 2 files")
        return None
    
    # Generate output filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_filename = f"{batch_name.lower().replace(' ', '_')}_{timestamp}.xlsx"
    output_path = f"examples/output/{output_filename}"
    
    try:
        print(f"\nAnalyzing {len(existing_files)} files...")
        if max_pages:
            print(f"Page limit: {max_pages} pages per document")
        else:
            print("Analyzing all pages (full analysis)")
        
        result_path = analyzer.analyze_pdfs(
            existing_files,
            max_pages=max_pages,
            output_path=output_path
        )
        
        print(f"✅ Batch complete: {result_path}")
        return result_path
        
    except Exception as e:
        print(f"❌ Batch failed: {e}")
        return None

def main():
    """
    Main batch processing function
    """
    print("PDF Change Analyzer - Batch Processing Example")
    print("=" * 50)
    
    # Create output directory
    os.makedirs("examples/output", exist_ok=True)
    
    # Define different document batches
    document_batches = [
        {
            "name": "Study Design Documents",
            "files": [
                "../inputs/XXyyyy-yyyy-study-design-1-0-0(english).pdf",
                "../inputs/XXyyyy-yyyy--study-design-2-0-4(english).pdf",
                "../inputs/XXyyyy-yyyy--study-design-3-0-21(english).pdf",
                "../inputs/XXyyyy-yyyy--study-design-4-0-0(english).pdf",
                "../inputs/XXyyyy-yyyy--study-design-4-0-1(english).pdf"
            ],
            "max_pages": 10  # Medium analysis
        },
        # You can add more batches here
        # {
        #     "name": "Protocol Documents",
        #     "files": [
        #         "../inputs/protocol_v1.pdf",
        #         "../inputs/protocol_v2.pdf",
        #         "../inputs/protocol_v3.pdf"
        #     ],
        #     "max_pages": None  # Full analysis
        # }
    ]
    
    # Process each batch
    successful_batches = 0
    total_batches = len(document_batches)
    
    for batch in document_batches:
        result = process_document_batch(
            batch["name"],
            batch["files"],
            batch.get("max_pages")
        )
        
        if result:
            successful_batches += 1
    
    # Summary
    print(f"\n{'='*60}")
    print("BATCH PROCESSING SUMMARY")
    print(f"{'='*60}")
    print(f"Total batches: {total_batches}")
    print(f"Successful: {successful_batches}")
    print(f"Failed: {total_batches - successful_batches}")
    
    if successful_batches > 0:
        print(f"\n📁 All reports saved in: examples/output/")
        print("\nEach report contains 6 comprehensive sheets:")
        print("  • Summary with change overview")
        print("  • Document information and statistics")
        print("  • Complete change listings")
        print("  • Detailed change analysis")
        print("  • Human-readable change descriptions")
        print("  • Category-based analysis")
    
    # Advanced batch processing options
    print(f"\n{'='*60}")
    print("ADVANCED OPTIONS")
    print(f"{'='*60}")
    print("You can customize this script to:")
    print("• Process documents by date ranges")
    print("• Filter by document types or keywords")
    print("• Generate summary reports across batches")
    print("• Export to different formats (CSV, JSON)")
    print("• Schedule automatic batch processing")

def process_by_date_range():
    """
    Example: Process documents within a specific date range
    This is a template function you can customize
    """
    # This function would filter documents by creation/modification date
    # and process them in chronological order
    pass

def generate_batch_summary():
    """
    Example: Generate a summary report across all batches
    This is a template function you can customize
    """
    # This function would combine results from multiple batch reports
    # into a master summary
    pass

if __name__ == "__main__":
    main()