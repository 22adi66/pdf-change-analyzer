"""
Full PDF Analyzer - Complete Document Analysis

This script processes ALL pages from each PDF document for comprehensive
change detection and analysis.
"""

import os
import sys
from simple_pdf_analyzer import SimplePDFAnalyzer


def main():
    """Main function for full PDF analysis."""
    print("=" * 70)
    print("   FULL PDF DOCUMENT ANALYSIS")
    print("=" * 70)
    print("   Processing ALL pages from each PDF document")
    print("   This provides the most comprehensive change detection")
    print("=" * 70)
    
    # Check if input folder exists
    input_folder = "inputs"
    if not os.path.exists(input_folder):
        print(f"❌ Error: '{input_folder}' folder not found!")
        print("Please create an 'inputs' folder and place your PDF files there.")
        return
    
    # Check for PDF files
    pdf_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.pdf')]
    if len(pdf_files) < 2:
        print(f"❌ Error: Need at least 2 PDF files for comparison.")
        print(f"Found {len(pdf_files)} PDF files in '{input_folder}' folder.")
        return
    
    print(f"✅ Found {len(pdf_files)} PDF files for analysis")
    
    # Initialize analyzer
    analyzer = SimplePDFAnalyzer(input_folder, "output")
    
    print("\n🚀 Starting FULL analysis...")
    print("⏰ This will process ALL pages and may take several minutes for large files.")
    print("📊 The analysis will be comprehensive and complete.\n")
    
    try:
        # Run full analysis (None means process all pages)
        report_path = analyzer.run_analysis(max_pages_per_file=None)
        
        if report_path:
            print(f"\n🎉 FULL ANALYSIS COMPLETE!")
            print(f"📊 Comprehensive Excel report generated: {report_path}")
            print("\n📋 Complete Report Contents:")
            print("   ✅ Summary - Statistics for all version transitions")
            print("   ✅ Detailed Changes - Every change from complete documents")
            print("   ✅ Version Matrix - Complete change mapping")
            print("   ✅ Statistics - Comprehensive analysis trends")
            print("\n✨ This report contains changes detected from ALL pages of each PDF!")
            
        else:
            print("\n❌ Analysis failed. Please check the error messages above.")
            
    except KeyboardInterrupt:
        print("\n\n⏹️  Analysis interrupted by user.")
        print("You can restart the analysis anytime by running this script again.")
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        print("Troubleshooting tips:")
        print("  • Ensure PDF files are not corrupted or password-protected")
        print("  • Check that files follow the expected naming pattern")
        print("  • Verify you have sufficient disk space and memory")
        print("  • Try with fewer/smaller PDF files if memory issues occur")


if __name__ == "__main__":
    main()