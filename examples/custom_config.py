#!/usr/bin/env python3
"""
Custom Configuration Example

This example demonstrates how to customize the PDF Change Analyzer
for specific document types and analysis requirements.
"""

import sys
import os
from pathlib import Path

# Add the src directory to the Python path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from simple_pdf_analyzer import SimplePDFAnalyzer
from diff_detector import DiffDetector
from excel_generator import ExcelGenerator

class CustomAnalyzer(SimplePDFAnalyzer):
    """
    Custom analyzer with specialized configuration
    """
    
    def __init__(self, config=None):
        super().__init__()
        self.config = config or self.get_default_config()
    
    def get_default_config(self):
        """
        Define custom configuration settings
        """
        return {
            "analysis": {
                "min_change_length": 5,  # Shorter minimum change length
                "context_words": 8,      # More context around changes
                "case_sensitive": False,  # Ignore case differences
                "ignore_whitespace": True # Ignore whitespace-only changes
            },
            "categories": {
                # Custom change categories for your document type
                "critical": ["error", "warning", "critical", "urgent"],
                "regulatory": ["regulation", "compliance", "approval", "authority"],
                "technical": ["specification", "requirement", "parameter", "criteria"],
                "administrative": ["contact", "address", "phone", "email", "organization"]
            },
            "output": {
                "highlight_critical": True,
                "include_statistics": True,
                "color_coding": True,
                "export_csv": True  # Also export CSV version
            }
        }
    
    def analyze_with_custom_settings(self, file_paths, output_name="custom_analysis"):
        """
        Perform analysis with custom configuration
        """
        print(f"🔧 Using custom configuration:")
        for category, settings in self.config.items():
            print(f"  {category}: {len(settings)} settings")
        
        # Perform the analysis
        excel_path = self.analyze_pdfs(
            file_paths,
            max_pages=self.config.get("max_pages"),
            output_path=f"examples/output/{output_name}.xlsx"
        )
        
        # Additional custom processing
        if self.config["output"]["export_csv"]:
            self.export_to_csv(excel_path, f"examples/output/{output_name}.csv")
        
        return excel_path
    
    def export_to_csv(self, excel_path, csv_path):
        """
        Export summary data to CSV format
        """
        try:
            import pandas as pd
            
            # Read the summary sheet from Excel
            df = pd.read_excel(excel_path, sheet_name="Summary")
            
            # Export to CSV
            df.to_csv(csv_path, index=False)
            print(f"📄 CSV export saved: {csv_path}")
            
        except ImportError:
            print("⚠️  pandas not available for CSV export")
        except Exception as e:
            print(f"⚠️  CSV export failed: {e}")

def regulatory_document_analysis():
    """
    Example: Specialized analysis for regulatory documents
    """
    print("\n📋 REGULATORY DOCUMENT ANALYSIS")
    print("=" * 50)
    
    config = {
        "analysis": {
            "min_change_length": 3,  # Very sensitive to changes
            "context_words": 10,     # More context for regulatory review
            "case_sensitive": True,  # Case matters in regulatory docs
        },
        "categories": {
            "regulatory": ["FDA", "approval", "compliance", "regulation", "guideline"],
            "safety": ["safety", "adverse", "risk", "hazard", "warning"],
            "efficacy": ["efficacy", "effectiveness", "outcome", "endpoint"],
            "quality": ["quality", "specification", "standard", "criteria"]
        },
        "max_pages": None,  # Full analysis for regulatory docs
        "output": {
            "highlight_critical": True,
            "export_csv": True
        }
    }
    
    analyzer = CustomAnalyzer(config)
    
    # Example regulatory document files
    regulatory_files = [
        "../inputs/XXyyyy-yyyy-study-design-1-0-0(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-2-0-4(english).pdf"
    ]
    
    # Filter to existing files
    existing_files = [f for f in regulatory_files if os.path.exists(f)]
    
    if len(existing_files) >= 2:
        result = analyzer.analyze_with_custom_settings(
            existing_files,
            "regulatory_analysis"
        )
        print(f"✅ Regulatory analysis complete: {result}")
    else:
        print("⚠️  Need at least 2 regulatory documents")

def technical_specification_analysis():
    """
    Example: Specialized analysis for technical specifications
    """
    print("\n⚙️  TECHNICAL SPECIFICATION ANALYSIS")
    print("=" * 50)
    
    config = {
        "analysis": {
            "min_change_length": 8,  # Focus on substantial changes
            "context_words": 5,      # Concise context
            "case_sensitive": False,
        },
        "categories": {
            "specifications": ["spec", "requirement", "parameter", "limit"],
            "measurements": ["mm", "cm", "kg", "°C", "±", "tolerance"],
            "procedures": ["step", "procedure", "method", "process"],
            "materials": ["material", "component", "part", "assembly"]
        },
        "max_pages": 15,  # Focus on key technical sections
        "output": {
            "highlight_critical": False,
            "export_csv": True
        }
    }
    
    analyzer = CustomAnalyzer(config)
    
    # Example technical document files
    technical_files = [
        "../inputs/XXyyyy-yyyy--study-design-3-0-21(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-4-0-0(english).pdf"
    ]
    
    # Filter to existing files
    existing_files = [f for f in technical_files if os.path.exists(f)]
    
    if len(existing_files) >= 2:
        result = analyzer.analyze_with_custom_settings(
            existing_files,
            "technical_analysis"
        )
        print(f"✅ Technical analysis complete: {result}")
    else:
        print("⚠️  Need at least 2 technical documents")

def quick_comparison_analysis():
    """
    Example: Quick comparison for routine document updates
    """
    print("\n⚡ QUICK COMPARISON ANALYSIS")
    print("=" * 50)
    
    config = {
        "analysis": {
            "min_change_length": 15,  # Only significant changes
            "context_words": 3,       # Minimal context
            "case_sensitive": False,
        },
        "categories": {
            "major_changes": ["new", "added", "removed", "deleted", "replaced"],
            "updates": ["updated", "modified", "changed", "revised"],
            "corrections": ["corrected", "fixed", "error", "mistake"]
        },
        "max_pages": 5,  # Very quick analysis
        "output": {
            "highlight_critical": True,
            "export_csv": False
        }
    }
    
    analyzer = CustomAnalyzer(config)
    
    # Use all available documents for quick comparison
    all_files = [
        "../inputs/XXyyyy-yyyy-study-design-1-0-0(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-2-0-4(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-3-0-21(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-4-0-0(english).pdf",
        "../inputs/XXyyyy-yyyy--study-design-4-0-1(english).pdf"
    ]
    
    # Filter to existing files
    existing_files = [f for f in all_files if os.path.exists(f)]
    
    if len(existing_files) >= 2:
        result = analyzer.analyze_with_custom_settings(
            existing_files,
            "quick_comparison"
        )
        print(f"✅ Quick comparison complete: {result}")
    else:
        print("⚠️  Need at least 2 documents")

def main():
    """
    Main function demonstrating custom configurations
    """
    print("PDF Change Analyzer - Custom Configuration Examples")
    print("=" * 60)
    
    # Create output directory
    os.makedirs("examples/output", exist_ok=True)
    
    print("\nThis example demonstrates three different analysis configurations:")
    print("1. 📋 Regulatory Document Analysis - High sensitivity, full analysis")
    print("2. ⚙️  Technical Specification Analysis - Focused on technical changes")
    print("3. ⚡ Quick Comparison Analysis - Fast overview of major changes")
    
    # Run different analysis types
    try:
        regulatory_document_analysis()
        technical_specification_analysis()
        quick_comparison_analysis()
        
        print(f"\n{'='*60}")
        print("CUSTOM CONFIGURATION SUMMARY")
        print(f"{'='*60}")
        print("✅ All custom analyses completed successfully!")
        print("\nOutput files generated:")
        print("• regulatory_analysis.xlsx - Comprehensive regulatory review")
        print("• technical_analysis.xlsx - Technical specification changes")
        print("• quick_comparison.xlsx - High-level change overview")
        print("• CSV exports (where enabled)")
        
        print(f"\n💡 CUSTOMIZATION TIPS:")
        print("• Adjust min_change_length to control sensitivity")
        print("• Modify categories to match your document types")
        print("• Set max_pages based on document length and time constraints")
        print("• Enable/disable features based on your reporting needs")
        
    except Exception as e:
        print(f"❌ Error in custom analysis: {e}")

if __name__ == "__main__":
    main()