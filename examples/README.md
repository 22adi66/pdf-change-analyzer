# PDF Change Analyzer Examples

This folder contains practical examples and sample outputs to help you understand how to use the PDF Change Analyzer effectively.

## Example Files

### 1. Basic Usage Example
- **File**: `basic_example.py`
- **Description**: Simple script showing how to analyze PDFs
- **Use Case**: Getting started with the analyzer

### 2. Batch Processing Example  
- **File**: `batch_processing.py`
- **Description**: Process multiple sets of PDFs
- **Use Case**: Large-scale document analysis

### 3. Custom Configuration Example
- **File**: `custom_config.py`
- **Description**: Customize analysis settings
- **Use Case**: Tailoring analysis for specific document types

### 4. Sample Output
- **File**: `sample_output.xlsx`
- **Description**: Example Excel report with all 6 sheets
- **Use Case**: Understanding the output format

## Running the Examples

### Prerequisites
Make sure you have installed the PDF Change Analyzer:
```bash
pip install -r requirements.txt
```

### Basic Example
```bash
cd examples/
python basic_example.py
```

### Batch Processing
```bash
python batch_processing.py
```

### Custom Configuration
```bash
python custom_config.py
```

## Understanding the Output

Each example generates different types of reports. Check the `examples/output/` folder for:

- **Quick analysis results**: Fast overview of changes
- **Detailed analysis results**: Comprehensive change detection  
- **Custom formatted reports**: Tailored output formats

## Modifying Examples

Feel free to modify these examples for your specific needs:

1. **Change file paths** to point to your PDFs
2. **Adjust analysis settings** (page limits, categories)
3. **Customize output formats** (Excel styling, additional sheets)
4. **Add custom change detection** logic

## Sample Data

For testing purposes, you can use the sample PDFs in the `sample_data/` folder. These demonstrate various types of changes:

- Version updates
- Date modifications  
- Content revisions
- Structural changes

## Getting Help

If you need help with these examples:

1. Check the comments in each Python file
2. Review the main documentation in `docs/`
3. Open an issue on GitHub if you encounter problems

## Contributing Examples

Have a useful example? Contribute it back:

1. Create a new Python file with clear comments
2. Add a description to this README
3. Test your example with sample data
4. Submit a pull request