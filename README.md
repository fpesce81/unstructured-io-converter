# Unstructured-IO Document Converter

A powerful document to Markdown converter using unstructured-io. Convert PDFs, Word documents, images, and more to clean Markdown format.

## ✨ Features

- 🔄 **Multi-format support**: PDF, DOCX, PPTX, XLSX, images, HTML, and more
- 🎯 **Interactive mode**: User-friendly prompts and file validation
- 🚀 **Simple usage**: One command to convert any document
- 🧹 **Text cleaning**: Automatic formatting and structure preservation
- 📊 **Element detection**: Identifies titles, paragraphs, lists, and tables
- 🖼️ **Image extraction**: Extract images from PDFs and documents

## 🚀 Quick Start

## 🚀 Quick Start

After restarting your computer, navigate to this folder and run:

```bash
# Navigate to the project folder
cd /Users/admin/Documents/Cursor/unstructured-io

# Run the interactive converter
uv run python pdf_to_markdown_example.py
```

That's it! The environment is automatically activated and ready to use.

## 📋 Installation

### Option 1: Using uv (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/unstructured-io-converter.git
cd unstructured-io-converter

# Install dependencies
uv sync

# Run the converter
uv run python pdf_to_markdown_example.py
```

### Option 2: Using pip

```bash
# Clone the repository
git clone https://github.com/yourusername/unstructured-io-converter.git
cd unstructured-io-converter

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the converter
python pdf_to_markdown_example.py
```

### System Dependencies

For full functionality, install these system dependencies:

**macOS:**
```bash
brew install libmagic poppler tesseract tesseract-lang libreoffice pandoc
```

**Ubuntu/Debian:**
```bash
sudo apt-get install libmagic-dev poppler-utils tesseract-ocr tesseract-ocr-eng libreoffice pandoc
```

**Windows:**
- Install [Tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
- Install [LibreOffice](https://www.libreoffice.org/download/)
- Install [Pandoc](https://pandoc.org/installing.html)

The project includes:

- **unstructured[all-docs]** - Full document support
- **System dependencies** - libmagic, poppler, tesseract, libreoffice, pandoc

## 📋 Basic Commands

### 1. Basic Document Partitioning

```python
from unstructured.partition.auto import partition

# Basic command to partition any document
elements = partition('document.pdf')
```

### 2. Convert PDF to Markdown

```python
from unstructured.partition.auto import partition

# Partition the PDF
elements = partition('document.pdf')

# Convert to Markdown
markdown_content = ""
for element in elements:
    if hasattr(element, 'text'):
        markdown_content += f"{element.text}\n\n"

# Save to file
with open('output.md', 'w') as f:
    f.write(markdown_content)
```

### 3. Advanced Partitioning Options

```python
# High-resolution processing for better layout detection
elements = partition('document.pdf', strategy='hi_res')

# Language-specific processing
elements = partition('document.pdf', languages=['en'])

# Extract images from PDFs
elements = partition('document.pdf', 
                   strategy='hi_res',
                   extract_images_in_pdf=True,
                   extract_image_block_output_dir='./images')

# Starting page number
elements = partition('document.pdf', starting_page_number=1)
```

### 4. Document Cleaning

```python
from unstructured.cleaners.core import clean_extra_whitespace, clean_bullets

# Clean text
cleaned_text = clean_extra_whitespace(element.text)
cleaned_text = clean_bullets(cleaned_text)
```

### 5. Document Chunking

```python
from unstructured.chunking.title import chunk_by_title

# Chunk by title
chunks = chunk_by_title(elements)
```

## 💻 Command Line Usage

### Interactive Python

```bash
uv run python
>>> from unstructured.partition.auto import partition
>>> elements = partition('document.pdf')
>>> for element in elements:
...     print(element.text)
```

### One-liner

```bash
uv run python -c "from unstructured.partition.auto import partition; elements = partition('document.pdf'); print([e.text for e in elements])"
```

## 📁 Supported File Types

With `unstructured[all-docs]`, you can process:

- **Text files**: `.txt`
- **PDFs**: `.pdf`
- **Microsoft Office**: `.docx`, `.pptx`, `.xlsx`
- **Images**: `.jpg`, `.png`, `.tiff`, `.bmp`, `.heic`
- **Web**: `.html`
- **Email**: `.eml`, `.msg`
- **E-books**: `.epub`
- **OpenDocument**: `.odt`
- **Markdown**: `.md`
- **Rich Text**: `.rtf`
- **Spreadsheets**: `.csv`, `.tsv`
- **ReStructuredText**: `.rst`
- **Org-mode**: `.org`

## 🧪 Testing Your Installation

Run the test script to verify everything is working:

```bash
uv run python test_installation.py
```

## 📖 Examples

### Basic Example

```bash
uv run python example_usage.py
```

### PDF to Markdown Conversion

```bash
# Interactive version (asks for file name)
uv run python pdf_to_markdown_example.py

# Simple converter (command line argument)
uv run python convert_document.py document.pdf

# Simple converter (interactive mode)
uv run python convert_document.py
```

## 🔧 System Dependencies

The following system dependencies are installed and available:

- **libmagic** - File type detection
- **poppler** - PDF processing
- **tesseract** - OCR for images and PDFs
- **libreoffice** - Microsoft Office document processing
- **pandoc** - Document format conversion

## 📊 Element Types

unstructured-io extracts different types of elements:

- **Title** - Document titles and headers
- **NarrativeText** - Regular paragraphs
- **ListItem** - List items
- **Table** - Tabular data
- **Image** - Images and figures
- **Text** - Generic text elements

## 🎯 Common Use Cases

1. **Document Processing Pipeline**

   ```python
   elements = partition('document.pdf')
   cleaned_elements = [clean_text(e.text) for e in elements]
   chunks = chunk_by_title(elements)
   ```

2. **Batch Processing**

   ```python
   import glob
   for file in glob.glob('*.pdf'):
       elements = partition(file)
       # Process elements...
   ```

3. **Content Extraction**

   ```python
   elements = partition('document.pdf')
   text_content = '\n'.join([e.text for e in elements])
   ```

## 🚨 Troubleshooting

### Common Issues

1. **Missing system dependencies**: Ensure all system dependencies are installed
2. **OCR not working**: Install tesseract language packs for your language
3. **PDF processing issues**: Use `strategy='hi_res'` for complex layouts

### Getting Help

- Check the [official documentation](https://docs.unstructured.io/)
- Review the example scripts in this repository
- Run the test script to verify installation

## 📝 License

This project uses unstructured-io under its respective license. See the unstructured-io documentation for licensing details.
