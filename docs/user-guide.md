# User Guide

## Quick Start

### Basic Usage

1. **Place your PDF files** in the `inputs/` folder
2. **Run the analyzer**:
   ```bash
   python run_analyzer.py
   ```
3. **Select analysis type** when prompted:
   - **Quick Analysis (1)**: First 5 pages of each PDF
   - **Medium Analysis (2)**: First 20 pages of each PDF  
   - **Full Analysis (3)**: Complete PDF documents

4. **Check results** in the `output/` folder

### Understanding the Output

The analyzer generates an Excel file with **6 comprehensive sheets**:

#### 1. Summary Sheet
- **Overview** of all detected changes
- **Change counts** by type and document
- **Processing statistics** and timing

#### 2. Document Info
- **File details** for each PDF
- **Page counts** and file sizes
- **Processing status** and any warnings

#### 3. All Changes
- **Complete list** of detected changes
- **Source and target** document references
- **Change types** and locations

#### 4. Detailed Changes
- **In-depth analysis** of each change
- **Before/after text** comparison
- **Context information** and impact assessment

#### 5. Change Descriptions
- **Human-readable explanations** of changes
- **Categorization** by change type
- **Severity** and importance indicators

#### 6. Category Analysis
- **Statistical breakdown** by change category
- **Trend analysis** across document versions
- **Visual indicators** for quick assessment

## Advanced Usage

### Command Line Options

```bash
# Quick analysis (5 pages)
python src/simple_pdf_analyzer.py --mode quick

# Full analysis
python src/simple_pdf_analyzer.py --mode full

# Custom page limit
python src/simple_pdf_analyzer.py --pages 10
```

### Analyzing Specific Documents

To analyze only certain PDFs:

1. **Create a subfolder** in `inputs/`
2. **Move desired PDFs** to the subfolder
3. **Update the file paths** in `run_analyzer.py`

### Customizing Change Detection

Edit `src/diff_detector.py` to modify:

#### Change Categories
```python
CHANGE_CATEGORIES = {
    'version': ['version', 'v.', 'v ', 'revision'],
    'date': ['date', 'updated', 'modified', 'amended'],
    'structure': ['section', 'chapter', 'appendix'],
    # Add your own categories
}
```

#### Sensitivity Settings
```python
# Minimum change length to report
MIN_CHANGE_LENGTH = 10

# Context words around changes
CONTEXT_WORDS = 5
```

## Change Types Explained

### 1. Version Information
- Version numbers (v1.0 → v2.0)
- Revision dates
- Document identifiers

### 2. Date/Time Changes
- Publication dates
- Effective dates
- Review schedules

### 3. Document Structure
- Section additions/removals
- Heading changes
- Table of contents updates

### 4. Protocol/Methodology
- Procedure modifications
- Requirement changes
- Process updates

### 5. Results/Findings
- Data updates
- Conclusion changes
- Analysis modifications

### 6. References
- Citation updates
- Bibliography changes
- Link modifications

### 7. Content Updates
- Text revisions
- Terminology changes
- General content edits

## Tips for Better Results

### PDF Preparation
- **Use text-based PDFs** (not scanned images)
- **Ensure consistent formatting** across versions
- **Remove password protection** if present

### File Organization
- **Use descriptive filenames** with version numbers
- **Sort files chronologically** for better comparison
- **Keep original files** as backup

### Performance Optimization
- **Start with quick analysis** for large documents
- **Use medium analysis** for most use cases
- **Reserve full analysis** for final reports

### Interpreting Results
- **Focus on high-priority changes** first
- **Review context** for each change
- **Check change descriptions** for clarity

## Troubleshooting

### Common Issues

#### No changes detected
- **Check PDF text extraction**: Some PDFs may be image-based
- **Verify file differences**: Files might be identical
- **Try different extraction method**: Switch between PyPDF2 and pdfplumber

#### Too many changes reported
- **Reduce sensitivity**: Increase `MIN_CHANGE_LENGTH`
- **Filter by category**: Focus on specific change types
- **Use quick analysis**: Limit to key sections

#### Performance issues
- **Use smaller page ranges** for initial testing
- **Check available memory**: Large PDFs require more RAM
- **Process files individually** if needed

### Error Messages

#### "Could not extract text from PDF"
- PDF may be password-protected or corrupted
- Try different PDF reader or re-save the file

#### "No valid PDF files found"
- Check file paths and extensions
- Ensure PDFs are in the correct folder

#### "Memory error during processing"
- Reduce page range or use quick analysis
- Close other applications to free memory

## Best Practices

### For Regular Use
1. **Create a standard workflow** for your document types
2. **Document your analysis settings** for consistency
3. **Archive results** with meaningful names
4. **Review change patterns** over time

### For Large Projects
1. **Process documents in batches** if needed
2. **Use version control** for your analysis results
3. **Create templates** for common report formats
4. **Automate repetitive tasks** with scripts

### For Collaboration
1. **Share the Excel output** with stakeholders
2. **Include analysis notes** in the summary sheet
3. **Standardize change categories** across teams
4. **Document your methodology** for reproducibility

## Getting Help

If you need assistance:

1. **Check this user guide** for common solutions
2. **Review the installation guide** for setup issues
3. **Check GitHub issues** for known problems
4. **Create a new issue** with detailed information

For feature requests or improvements, please open an issue on GitHub.