# Installation Guide

## System Requirements

### Minimum Requirements
- **Python**: 3.7 or higher
- **RAM**: 2GB (4GB+ recommended for large PDFs)
- **Storage**: 100MB free space
- **OS**: Windows 10+, macOS 10.14+, or Linux

### Recommended Setup
- **Python**: 3.9+ for best performance
- **RAM**: 8GB for processing large documents
- **Storage**: 1GB for multiple reports and temporary files

## Installation Methods

### Method 1: Git Clone (Recommended)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/pdf-change-analyzer.git
   cd pdf-change-analyzer
   ```

2. **Create virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python run_analyzer.py --help
   ```

### Method 2: Direct Download

1. **Download ZIP file** from GitHub
2. **Extract** to your desired location
3. **Follow steps 2-4** from Method 1

### Method 3: pip install (Future)
```bash
pip install pdf-change-analyzer
```
*Note: PyPI package coming soon*

## Platform-Specific Instructions

### Windows

1. **Install Python** from [python.org](https://python.org/downloads/)
   - Check "Add Python to PATH" during installation
   
2. **Open Command Prompt** or PowerShell
   
3. **Follow installation steps** above

### macOS

1. **Install Python** using Homebrew (recommended)
   ```bash
   brew install python
   ```
   
2. **Or download** from [python.org](https://python.org/downloads/)

3. **Open Terminal** and follow installation steps

### Linux (Ubuntu/Debian)

1. **Update package list**
   ```bash
   sudo apt update
   ```
   
2. **Install Python and pip**
   ```bash
   sudo apt install python3 python3-pip python3-venv
   ```
   
3. **Follow installation steps** above

## Troubleshooting

### Common Issues

#### "Python not found"
- **Windows**: Reinstall Python and check "Add to PATH"
- **macOS/Linux**: Use `python3` instead of `python`

#### "Permission denied"
- **Solution**: Use virtual environment or add `--user` flag
  ```bash
  pip install --user -r requirements.txt
  ```

#### "Module not found"
- **Check virtual environment** is activated
- **Reinstall dependencies**:
  ```bash
  pip install --force-reinstall -r requirements.txt
  ```

#### PDF processing errors
- **Install additional dependencies**:
  ```bash
  pip install pdfplumber PyPDF4
  ```

### Getting Help

1. **Check the logs** in the terminal output
2. **Try with different PDF files** to isolate the issue
3. **Open an issue** on GitHub with:
   - Your operating system
   - Python version (`python --version`)
   - Full error message
   - Sample PDF (remove sensitive content)

## Next Steps

After installation:
1. **Place PDF files** in the `inputs/` folder
2. **Run the analyzer**: `python run_analyzer.py`
3. **Check the output** in the `output/` folder
4. **Read the user guide** for advanced usage

## Updating

To update to the latest version:
```bash
git pull origin main
pip install -r requirements.txt
```