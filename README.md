# 📄 PDF Change Analyzer

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/yourusername/pdf-change-analyzer/graphs/commit-activity)

A comprehensive Python tool that analyzes changes between different versions of PDF documents and generates detailed Excel reports with change tracking, categorization, and detailed descriptions.

## 🌟 Features

### 📊 **Comprehensive Change Detection**
- **Smart Analysis**: Detects additions, deletions, and modifications between PDF versions
- **Detailed Descriptions**: Human-readable explanations of what exactly changed
- **Change Categorization**: Automatically categorizes changes into 7 types:
  - Version Information
  - Date/Time Information  
  - Document Structure
  - Protocol/Methodology
  - Results/Findings
  - References
  - Content Updates

### 📈 **Professional Excel Reports**
- **6 Detailed Sheets** with comprehensive analysis
- **Color-coded changes** for easy visualization
- **Category analysis** with examples and statistics
- **Version matrix** showing all document transitions
- **Executive summaries** suitable for stakeholders

### 🚀 **Flexible Analysis Options**
- **Quick Analysis** (10 pages) - Fast preview
- **Medium Analysis** (50 pages) - Balanced approach
- **Full Analysis** (ALL pages) - Complete document comparison
- **Interactive launcher** with user-friendly menu

### 🛠️ **Robust Processing**
- **Multiple PDF libraries** for maximum compatibility
- **Error handling** for problematic documents
- **Progress indicators** for long operations
- **Memory-efficient** processing for large files

## 🎯 Quick Start

### Prerequisites
- Python 3.7 or higher
- Windows, macOS, or Linux

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/pdf-change-analyzer.git
   cd pdf-change-analyzer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Place your PDF files**
   ```bash
   # Copy your PDF files to the inputs folder
   cp your-pdfs/*.pdf inputs/
   ```

4. **Run the analyzer**
   ```bash
   python run_analyzer.py
   ```

## 📖 Usage

### Interactive Mode (Recommended)
```bash
python run_analyzer.py
```
Choose from three analysis options:
- **Quick Analysis** (10 pages per PDF) - Fast for initial review
- **Medium Analysis** (50 pages per PDF) - Good balance  
- **Full Analysis** (ALL pages) - Complete document comparison

### Direct Commands
```bash
# Quick analysis
python src/simple_pdf_analyzer.py

# Full analysis (all pages)
python src/full_pdf_analyzer.py
```

## 📊 Sample Output

### Excel Report Contents
1. **Summary Sheet** - High-level statistics and change overview
2. **Detailed Changes** - Line-by-line changes with full context
3. **Change Descriptions** - Human-readable change explanations
4. **Category Analysis** - Changes grouped by type with examples
5. **Version Matrix** - Cross-reference of all version pairs
6. **Statistics** - Comprehensive analysis and trends

### Sample Change Description
Instead of basic: `MODIFICATION at line 15`

You get detailed:
```
Change Type: MODIFICATION
Category: Version Information
Description: Modified version information: removed 'Version 2.0.4' and added 'Version 3.0.21'
Section Context: TITLE PAGE - DOCUMENT VERSION
Line: 15
```

## 📁 Project Structure

```
pdf-change-analyzer/
├── src/                          # Source code
│   ├── pdf_extractor.py         # PDF text extraction
│   ├── diff_detector.py         # Change detection algorithms
│   ├── excel_generator.py       # Excel report generation
│   ├── simple_pdf_analyzer.py   # Configurable analyzer
│   └── full_pdf_analyzer.py     # Complete document analyzer
├── inputs/                       # Place PDF files here
├── output/                       # Generated reports
├── docs/                         # Documentation
├── examples/                     # Example outputs
├── run_analyzer.py              # Main interactive launcher
├── requirements.txt             # Dependencies
└── README.md                    # This file
```

## 📋 Requirements

### Python Packages
```
PyPDF2>=3.0.0
openpyxl>=3.1.0  
pandas>=1.5.0
pdfplumber>=0.9.0
```

### System Requirements
- **Memory**: 2GB+ RAM (4GB+ recommended for large PDFs)
- **Storage**: 100MB+ free space for reports
- **OS**: Windows 10+, macOS 10.14+, or Linux

## 🎨 Example Workflow

1. **Prepare Documents**
   ```
   inputs/
   ├── document-v1.0.0.pdf
   ├── document-v2.0.0.pdf
   └── document-v3.0.0.pdf
   ```

2. **Run Analysis**
   ```bash
   python run_analyzer.py
   # Choose "Full Analysis" for complete comparison
   ```

3. **Review Results**
   ```
   output/
   └── pdf_changes_report_20240922_143020.xlsx
   ```

## 🔧 Configuration

### PDF File Naming
The analyzer expects PDF files to follow version patterns:
- `document-v1.0.0.pdf`
- `study-design-2-0-4.pdf`
- `protocol-version-3-1-2.pdf`

### Customization
- Modify `src/diff_detector.py` to adjust change detection sensitivity
- Update `src/excel_generator.py` to customize report formatting
- Configure page limits in analysis scripts

## 📚 Documentation

- [Installation Guide](docs/installation.md)
- [User Manual](docs/user_guide.md)
- [API Documentation](docs/api.md)
- [Troubleshooting](docs/troubleshooting.md)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **PyPDF2** - PDF text extraction
- **pdfplumber** - Advanced PDF processing
- **openpyxl** - Excel file generation
- **pandas** - Data analysis and processing

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/pdf-change-analyzer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/pdf-change-analyzer/discussions)
- **Documentation**: [Wiki](https://github.com/yourusername/pdf-change-analyzer/wiki)

## 🚀 Roadmap

- [ ] **Web Interface** - Browser-based analysis
- [ ] **API Endpoints** - REST API for integration
- [ ] **Cloud Support** - AWS/Azure blob storage integration
- [ ] **Advanced Visualizations** - Charts and graphs in reports
- [ ] **Multi-language Support** - Analysis in multiple languages
- [ ] **Real-time Monitoring** - Automated change detection

---

**⭐ Star this repository if you find it useful!**

Made with ❤️ for document analysis and change tracking.