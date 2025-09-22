# API Documentation

## Core Modules

### pdf_extractor.py

#### `PDFExtractor` Class

Main class for extracting text from PDF documents.

```python
from src.pdf_extractor import PDFExtractor

extractor = PDFExtractor()
text = extractor.extract_text_from_pdf("document.pdf")
```

##### Methods

###### `extract_text_from_pdf(file_path, max_pages=None)`
Extracts text from a PDF file.

**Parameters:**
- `file_path` (str): Path to the PDF file
- `max_pages` (int, optional): Maximum number of pages to process

**Returns:**
- `str`: Extracted text content

**Raises:**
- `FileNotFoundError`: If PDF file doesn't exist
- `Exception`: For PDF processing errors

**Example:**
```python
# Extract first 10 pages
text = extractor.extract_text_from_pdf("doc.pdf", max_pages=10)

# Extract all pages
text = extractor.extract_text_from_pdf("doc.pdf")
```

###### `extract_sample_text(file_path, sample_size=5)`
Extracts text from a sample of pages.

**Parameters:**
- `file_path` (str): Path to the PDF file
- `sample_size` (int): Number of pages to extract (default: 5)

**Returns:**
- `str`: Sample text content

### diff_detector.py

#### `Change` Class

Data class representing a detected change.

```python
from src.diff_detector import Change

change = Change(
    type="version",
    before="Version 1.0",
    after="Version 2.0",
    context="Document header",
    description="Version number updated",
    category="Version Information",
    severity="Medium"
)
```

##### Attributes

- `type` (str): Type of change detected
- `before` (str): Original text
- `after` (str): Modified text  
- `context` (str): Surrounding context
- `description` (str): Human-readable description
- `category` (str): Change category
- `severity` (str): Impact level (Low/Medium/High)

#### `DiffDetector` Class

Main class for detecting changes between documents.

##### Methods

###### `detect_changes(text1, text2, doc1_name="Doc1", doc2_name="Doc2")`
Detects changes between two text documents.

**Parameters:**
- `text1` (str): Original document text
- `text2` (str): Modified document text
- `doc1_name` (str): Name of first document
- `doc2_name` (str): Name of second document

**Returns:**
- `List[Change]`: List of detected changes

**Example:**
```python
from src.diff_detector import DiffDetector

detector = DiffDetector()
changes = detector.detect_changes(
    "Original text", 
    "Modified text",
    "v1.0.pdf",
    "v2.0.pdf"
)
```

###### `categorize_change(change_text)`
Categorizes a change based on its content.

**Parameters:**
- `change_text` (str): Text of the change

**Returns:**
- `str`: Category name

### excel_generator.py

#### `ExcelGenerator` Class

Generates Excel reports from detected changes.

##### Methods

###### `generate_report(changes, output_path, document_info=None)`
Generates comprehensive Excel report.

**Parameters:**
- `changes` (List[Change]): List of detected changes
- `output_path` (str): Path for output Excel file
- `document_info` (dict): Document metadata

**Returns:**
- `str`: Path to generated Excel file

**Example:**
```python
from src.excel_generator import ExcelGenerator

generator = ExcelGenerator()
generator.generate_report(
    changes=detected_changes,
    output_path="report.xlsx",
    document_info={
        "doc1.pdf": {"pages": 10, "size": "1.2MB"},
        "doc2.pdf": {"pages": 12, "size": "1.4MB"}
    }
)
```

### simple_pdf_analyzer.py

#### `SimplePDFAnalyzer` Class

High-level interface for PDF comparison.

##### Methods

###### `analyze_pdfs(file_paths, max_pages=None, output_path=None)`
Analyzes multiple PDF files and generates report.

**Parameters:**
- `file_paths` (List[str]): List of PDF file paths
- `max_pages` (int, optional): Maximum pages per document
- `output_path` (str, optional): Custom output path

**Returns:**
- `str`: Path to generated report

**Example:**
```python
from src.simple_pdf_analyzer import SimplePDFAnalyzer

analyzer = SimplePDFAnalyzer()
report_path = analyzer.analyze_pdfs([
    "inputs/doc1.pdf",
    "inputs/doc2.pdf",
    "inputs/doc3.pdf"
], max_pages=20)
```

## Configuration

### Environment Variables

Set these environment variables to customize behavior:

```bash
# Output directory
export PDF_ANALYZER_OUTPUT_DIR="./custom_output"

# Default page limit
export PDF_ANALYZER_MAX_PAGES="50"

# Logging level
export PDF_ANALYZER_LOG_LEVEL="INFO"
```

### Configuration File

Create `config.json` in the project root:

```json
{
    "extraction": {
        "default_max_pages": 20,
        "fallback_library": "pdfplumber",
        "timeout_seconds": 300
    },
    "detection": {
        "min_change_length": 10,
        "context_words": 5,
        "case_sensitive": false
    },
    "output": {
        "excel_format": "xlsx",
        "include_timestamps": true,
        "color_coding": true
    }
}
```

## Error Handling

### Exception Classes

#### `PDFExtractionError`
Raised when PDF text extraction fails.

```python
try:
    text = extractor.extract_text_from_pdf("document.pdf")
except PDFExtractionError as e:
    print(f"Failed to extract text: {e}")
```

#### `AnalysisError`
Raised when document analysis fails.

```python
try:
    changes = detector.detect_changes(text1, text2)
except AnalysisError as e:
    print(f"Analysis failed: {e}")
```

### Error Codes

- `PDF_001`: File not found
- `PDF_002`: Corrupted PDF file
- `PDF_003`: Password-protected PDF
- `DIFF_001`: Empty document content
- `DIFF_002`: Analysis timeout
- `EXCEL_001`: Write permission denied

## Extending the Library

### Custom Change Detectors

Create a custom change detector:

```python
from src.diff_detector import DiffDetector

class CustomDetector(DiffDetector):
    def detect_custom_changes(self, text1, text2):
        # Your custom logic here
        return custom_changes
```

### Custom Output Formats

Add support for new output formats:

```python
from src.excel_generator import ExcelGenerator

class JSONGenerator(ExcelGenerator):
    def generate_json_report(self, changes, output_path):
        # Generate JSON instead of Excel
        pass
```

### Plugin System

Create plugins by implementing the `AnalyzerPlugin` interface:

```python
class MyPlugin:
    def process_changes(self, changes):
        # Process changes
        return modified_changes
    
    def generate_custom_output(self, changes, output_path):
        # Custom output generation
        pass
```

## Performance Optimization

### Memory Management

For large PDFs:
```python
# Process in chunks
analyzer.analyze_pdfs(
    file_paths, 
    max_pages=10,  # Limit pages
    chunk_size=1000  # Process text in chunks
)
```

### Parallel Processing

Enable parallel processing:
```python
analyzer = SimplePDFAnalyzer(parallel=True, max_workers=4)
```

### Caching

Enable text extraction caching:
```python
extractor = PDFExtractor(cache_enabled=True, cache_dir="./cache")
```

## Testing

### Unit Tests

Run the test suite:
```bash
python -m pytest tests/
```

### Integration Tests

Test with sample documents:
```bash
python tests/integration_test.py
```

### Performance Tests

Benchmark performance:
```bash
python tests/performance_test.py
```

## Contributing

See [CONTRIBUTING.md](../CONTRIBUTING.md) for development guidelines.

## Version History

- **v1.0.0**: Initial release with basic change detection
- **v1.1.0**: Added detailed change descriptions
- **v1.2.0**: Enhanced Excel reporting with 6 sheets
- **v2.0.0**: Complete rewrite with improved accuracy