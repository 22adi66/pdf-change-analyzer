#!/usr/bin/env python3
"""
Repository Validation Script

This script validates that the PDF Change Analyzer repository
is properly set up and all components are working.
"""

import sys
import os
from pathlib import Path
import importlib.util

def check_file_exists(file_path, description):
    """Check if a file exists and report status"""
    if os.path.exists(file_path):
        print(f"✅ {description}: {file_path}")
        return True
    else:
        print(f"❌ Missing {description}: {file_path}")
        return False

def check_directory_structure():
    """Validate the directory structure"""
    print("🏗️  CHECKING DIRECTORY STRUCTURE")
    print("=" * 50)
    
    required_dirs = [
        ("src", "Source code directory"),
        ("docs", "Documentation directory"),
        ("examples", "Examples directory"),
        ("examples/output", "Examples output directory"),
        ("inputs", "Input PDFs directory"),
        ("output", "Output reports directory"),
        (".github", "GitHub configuration directory"),
        (".github/ISSUE_TEMPLATE", "GitHub issue templates")
    ]
    
    all_good = True
    for dir_path, description in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ {description}: {dir_path}/")
        else:
            print(f"❌ Missing {description}: {dir_path}/")
            all_good = False
    
    return all_good

def check_source_files():
    """Validate source code files"""
    print("\n📁 CHECKING SOURCE FILES")
    print("=" * 50)
    
    required_files = [
        ("src/pdf_extractor.py", "PDF text extraction module"),
        ("src/diff_detector.py", "Change detection module"),
        ("src/excel_generator.py", "Excel report generation"),
        ("src/simple_pdf_analyzer.py", "Main analyzer class"),
        ("src/full_pdf_analyzer.py", "Full document analyzer"),
        ("src/run_analyzer.py", "Interactive launcher"),
        ("run_analyzer.py", "Main entry point")
    ]
    
    all_good = True
    for file_path, description in required_files:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_documentation():
    """Validate documentation files"""
    print("\n📚 CHECKING DOCUMENTATION")
    print("=" * 50)
    
    required_docs = [
        ("README.md", "Main project README"),
        ("docs/installation.md", "Installation guide"),
        ("docs/user-guide.md", "User manual"),
        ("docs/api.md", "API documentation"),
        ("CONTRIBUTING.md", "Contributing guidelines"),
        ("LICENSE", "License file"),
        ("requirements.txt", "Python dependencies"),
        ("setup.py", "Package setup script"),
        (".gitignore", "Git ignore rules"),
        ("GITHUB_SETUP.md", "GitHub setup guide")
    ]
    
    all_good = True
    for file_path, description in required_docs:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_examples():
    """Validate example files"""
    print("\n💡 CHECKING EXAMPLES")
    print("=" * 50)
    
    example_files = [
        ("examples/README.md", "Examples documentation"),
        ("examples/basic_example.py", "Basic usage example"),
        ("examples/batch_processing.py", "Batch processing example"),
        ("examples/custom_config.py", "Custom configuration example")
    ]
    
    all_good = True
    for file_path, description in example_files:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_github_config():
    """Validate GitHub configuration"""
    print("\n🐙 CHECKING GITHUB CONFIGURATION")
    print("=" * 50)
    
    github_files = [
        (".github/ISSUE_TEMPLATE/bug_report.md", "Bug report template"),
        (".github/ISSUE_TEMPLATE/feature_request.md", "Feature request template"),
        (".github/ISSUE_TEMPLATE/documentation.md", "Documentation template")
    ]
    
    all_good = True
    for file_path, description in github_files:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_python_imports():
    """Test if Python modules can be imported"""
    print("\n🐍 CHECKING PYTHON IMPORTS")
    print("=" * 50)
    
    # Add src directory to path
    src_path = Path(__file__).parent.parent / "src"
    sys.path.insert(0, str(src_path))
    
    modules_to_test = [
        ("pdf_extractor", "PDF extraction module"),
        ("diff_detector", "Change detection module"),
        ("excel_generator", "Excel generation module"),
        ("simple_pdf_analyzer", "Main analyzer module")
    ]
    
    all_good = True
    for module_name, description in modules_to_test:
        try:
            module = importlib.import_module(module_name)
            print(f"✅ {description}: {module_name}")
        except ImportError as e:
            print(f"❌ Failed to import {description}: {e}")
            all_good = False
        except Exception as e:
            print(f"⚠️  Warning in {description}: {e}")
    
    return all_good

def check_dependencies():
    """Check if required dependencies are available"""
    print("\n📦 CHECKING DEPENDENCIES")
    print("=" * 50)
    
    required_packages = [
        ("PyPDF2", "PDF processing"),
        ("pdfplumber", "Alternative PDF processing"),
        ("openpyxl", "Excel file generation"),
        ("pandas", "Data manipulation"),
        ("pathlib", "Path handling"),
        ("datetime", "Date/time utilities"),
        ("difflib", "Text comparison")
    ]
    
    all_good = True
    for package, description in required_packages:
        try:
            __import__(package)
            print(f"✅ {description}: {package}")
        except ImportError:
            print(f"❌ Missing {description}: {package}")
            all_good = False
    
    return all_good

def check_input_files():
    """Check for sample PDF files"""
    print("\n📄 CHECKING INPUT FILES")
    print("=" * 50)
    
    input_dir = "inputs"
    if os.path.exists(input_dir):
        pdf_files = [f for f in os.listdir(input_dir) if f.lower().endswith('.pdf')]
        
        if pdf_files:
            print(f"✅ Found {len(pdf_files)} PDF files:")
            for pdf_file in pdf_files:
                print(f"   • {pdf_file}")
            return True
        else:
            print("⚠️  No PDF files found in inputs/ directory")
            print("   Add your PDF files to test the analyzer")
            return False
    else:
        print("❌ inputs/ directory not found")
        return False

def main():
    """Main validation function"""
    print("🔍 PDF CHANGE ANALYZER - REPOSITORY VALIDATION")
    print("=" * 60)
    print("This script validates your repository setup...")
    
    # Change to repository root directory
    repo_root = Path(__file__).parent.parent
    os.chdir(repo_root)
    print(f"📁 Repository root: {repo_root.absolute()}")
    
    # Run all checks
    checks = [
        ("Directory Structure", check_directory_structure),
        ("Source Files", check_source_files),
        ("Documentation", check_documentation),
        ("Examples", check_examples),
        ("GitHub Configuration", check_github_config),
        ("Python Imports", check_python_imports),
        ("Dependencies", check_dependencies),
        ("Input Files", check_input_files)
    ]
    
    results = {}
    for check_name, check_function in checks:
        results[check_name] = check_function()
    
    # Summary
    print(f"\n{'='*60}")
    print("VALIDATION SUMMARY")
    print(f"{'='*60}")
    
    passed = sum(results.values())
    total = len(results)
    
    for check_name, passed_check in results.items():
        status = "✅ PASS" if passed_check else "❌ FAIL"
        print(f"{status} {check_name}")
    
    print(f"\nOverall: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🎉 REPOSITORY VALIDATION SUCCESSFUL!")
        print("Your PDF Change Analyzer repository is ready for GitHub!")
        print("\nNext steps:")
        print("1. Review the GITHUB_SETUP.md guide")
        print("2. Create your GitHub repository")
        print("3. Push your code to GitHub")
        print("4. Test the analyzer with your PDF files")
    else:
        print(f"\n⚠️  VALIDATION ISSUES FOUND")
        print("Please fix the issues above before proceeding to GitHub.")
        print("Check the installation guide for help.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)