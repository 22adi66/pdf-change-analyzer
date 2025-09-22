"""
PDF Change Analyzer - Main Launcher

This script provides an easy-to-use interface for analyzing PDF document changes.
Users can choose between quick analysis (sample pages) or full analysis (all pages).
"""

import os
import sys
from simple_pdf_analyzer import SimplePDFAnalyzer


def print_banner():
    """Print application banner."""
    print("=" * 70)
    print("   PDF DOCUMENT CHANGE ANALYZER")
    print("=" * 70)
    print("   Analyzes changes between PDF document versions")
    print("   Generates comprehensive Excel reports")
    print("=" * 70)


def check_input_folder():
    """Check if input folder exists and has PDF files."""
    input_folder = "inputs"
    
    if not os.path.exists(input_folder):
        print(f"❌ Error: '{input_folder}' folder not found!")
        print("Please create an 'inputs' folder and place your PDF files there.")
        return False
    
    pdf_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.pdf')]
    
    if len(pdf_files) < 2:
        print(f"❌ Error: Need at least 2 PDF files for comparison.")
        print(f"Found {len(pdf_files)} PDF files in '{input_folder}' folder.")
        return False
    
    print(f"✅ Found {len(pdf_files)} PDF files in '{input_folder}' folder:")
    for i, filename in enumerate(sorted(pdf_files), 1):
        print(f"   {i}. {filename}")
    
    return True


def get_user_choice():
    """Get user's choice for analysis type."""
    print("\nAnalysis Options:")
    print("1. Quick Analysis (10 pages per PDF) - Fast for initial review")
    print("2. Medium Analysis (50 pages per PDF) - Good balance")
    print("3. Full Analysis (ALL pages) - Complete analysis of entire documents")
    print("4. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                return 10
            elif choice == '2':
                return 50
            elif choice == '3':
                return None  # None means process all pages
            elif choice == '4':
                print("Goodbye!")
                sys.exit(0)
            else:
                print("Please enter a valid choice (1-4)")
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)
        except Exception:
            print("Please enter a valid choice (1-4)")


def main():
    """Main function."""
    print_banner()
    
    # Check if input folder and files exist
    if not check_input_folder():
        input("\nPress Enter to exit...")
        return
    
    # Get user's choice
    max_pages = get_user_choice()
    
    # Initialize analyzer
    analyzer = SimplePDFAnalyzer("inputs", "output")
    
    if max_pages is None:
        print(f"\nStarting FULL analysis - processing ALL pages from each PDF...")
        print("This will take longer but provide complete change detection.")
    else:
        print(f"\nStarting analysis with maximum {max_pages} pages per PDF...")
        print("This may take a few minutes depending on file size and complexity.")
    
    try:
        # Run analysis
        report_path = analyzer.run_analysis(max_pages)
        
        if report_path:
            print(f"\n🎉 SUCCESS!")
            print(f"📊 Excel report generated: {report_path}")
            print("\n📋 Report Contents:")
            print("   • Summary Sheet - High-level statistics")
            print("   • Detailed Changes - All changes with context")
            print("   • Version Matrix - Change counts between versions")
            print("   • Statistics - Analysis and trends")
            
            if max_pages is None:
                print(f"\n✅ Complete analysis: Processed ALL pages from each PDF")
            elif max_pages < 999999:
                print(f"\n⚠️  Note: Analysis used first {max_pages} pages of each PDF")
                print("   For complete analysis, choose 'Full Analysis' option")
            
            print(f"\n📁 Report saved in: {os.path.abspath('output')}")
            
        else:
            print("\n❌ Analysis failed. Please check the error messages above.")
            
    except KeyboardInterrupt:
        print("\n\n⏹️  Analysis interrupted by user.")
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        print("Please check that:")
        print("  • PDF files are not corrupted")
        print("  • Files follow the expected naming pattern")
        print("  • You have write permissions in the output folder")
    
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()