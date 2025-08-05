#!/usr/bin/env python3
"""
Interactive PDF to Markdown converter using unstructured-io.
This script asks the user for a file name and converts it to Markdown format.
"""

import sys
import os
from pathlib import Path
from typing import List

def get_user_file():
    """Ask the user for a file name and validate it exists."""
    print("🚀 Interactive PDF to Markdown Converter")
    print("=" * 50)
    
    while True:
        # Ask for file name
        filename = input("\n📁 Enter the path to your document (PDF, DOCX, TXT, etc.): ").strip()
        
        # Remove quotes if user added them
        filename = filename.strip('"\'')
        
        # Check if file exists
        if not os.path.exists(filename):
            print(f"❌ Error: File '{filename}' not found.")
            retry = input("Try again? (y/n): ").strip().lower()
            if retry != 'y':
                print("👋 Goodbye!")
                sys.exit(0)
            continue
        
        # Check if it's a file (not a directory)
        if not os.path.isfile(filename):
            print(f"❌ Error: '{filename}' is not a file.")
            retry = input("Try again? (y/n): ").strip().lower()
            if retry != 'y':
                print("👋 Goodbye!")
                sys.exit(0)
            continue
        
        print(f"✅ Found file: {filename}")
        return filename

def basic_partition_command(filename: str):
    """Demonstrate the basic partition command."""
    print(f"\n🔍 Processing document...")
    print("=" * 40)
    
    from unstructured.partition.auto import partition
    
    try:
        # Basic command: partition(filename)
        elements = partition(filename)
        
        print(f"Command: partition('{filename}')")
        print(f"Result: {len(elements)} elements extracted")
        
        # Show first few elements as preview
        print(f"\n📄 Document preview (first 5 elements):")
        for i, element in enumerate(elements[:5], 1):
            element_type = type(element).__name__
            text_preview = element.text[:80] + "..." if len(element.text) > 80 else element.text
            print(f"  {i}. [{element_type}] {text_preview}")
        
        if len(elements) > 5:
            print(f"  ... and {len(elements) - 5} more elements")
        
        return elements
    
    except Exception as e:
        print(f"❌ Error processing file: {e}")
        return None

def convert_to_markdown(elements: List, original_filename: str):
    """Convert elements to Markdown format."""
    print(f"\n📝 Converting to Markdown")
    print("=" * 40)
    
    if not elements:
        print("❌ No elements to convert!")
        return None
    
    markdown_content = ""
    
    for element in elements:
        element_type = type(element).__name__
        
        if element_type == "Title":
            # Convert titles to Markdown headers
            markdown_content += f"# {element.text}\n\n"
        elif element_type == "NarrativeText":
            # Convert narrative text to paragraphs
            markdown_content += f"{element.text}\n\n"
        elif element_type == "ListItem":
            # Convert list items to Markdown lists
            markdown_content += f"- {element.text}\n"
        else:
            # Handle other element types
            markdown_content += f"{element.text}\n\n"
    
    # Generate output filename based on original filename
    original_path = Path(original_filename)
    output_file = f"{original_path.stem}_converted.md"
    
    # Save to file
    Path(output_file).write_text(markdown_content)
    print(f"✅ Converted to Markdown: {output_file}")
    print(f"📄 Content preview:")
    print("-" * 30)
    print(markdown_content[:300] + "..." if len(markdown_content) > 300 else markdown_content)
    
    return output_file

def advanced_partition_options(filename: str):
    """Demonstrate advanced partition options."""
    print(f"\n⚙️  Advanced Processing Options")
    print("=" * 40)
    
    from unstructured.partition.auto import partition
    
    try:
        # 1. High-resolution strategy for better layout detection
        print("1. High-resolution strategy:")
        elements_hi_res = partition(filename, strategy="hi_res")
        print(f"   Elements with hi_res strategy: {len(elements_hi_res)}")
        
        # 2. Language detection
        print("2. Language detection:")
        elements_with_lang = partition(filename, languages=["en"])
        print(f"   Elements with language detection: {len(elements_with_lang)}")
        
        # 3. Starting page number
        print("3. Starting page number:")
        elements_with_page = partition(filename, starting_page_number=1)
        print(f"   Elements with page numbering: {len(elements_with_page)}")
        
        # 4. Extract images (for PDFs with images)
        print("4. Image extraction (for PDFs):")
        try:
            elements_with_images = partition(
                filename, 
                strategy="hi_res",
                extract_images_in_pdf=True,
                extract_image_block_output_dir="./extracted_images"
            )
            print(f"   Elements with image extraction: {len(elements_with_images)}")
        except Exception as e:
            print(f"   Image extraction not applicable for this file type: {e}")
    
    except Exception as e:
        print(f"❌ Error with advanced options: {e}")

def demonstrate_cleaning_and_processing(filename: str):
    """Demonstrate cleaning and processing options."""
    print(f"\n🧹 Cleaning and Processing Options")
    print("=" * 40)
    
    from unstructured.cleaners.core import clean_extra_whitespace, clean_bullets, clean_ordered_bullets
    from unstructured.partition.auto import partition
    
    try:
        # Process document
        elements = partition(filename)
        
        # Clean the text
        cleaned_elements = []
        for element in elements:
            cleaned_text = clean_extra_whitespace(element.text)
            cleaned_text = clean_bullets(cleaned_text)
            cleaned_text = clean_ordered_bullets(cleaned_text)
            
            # Create a new element with cleaned text
            from unstructured.documents.elements import Text
            cleaned_element = Text(cleaned_text, metadata=element.metadata)
            cleaned_elements.append(cleaned_element)
        
        print(f"✅ Cleaned {len(cleaned_elements)} elements")
        
        # Convert cleaned elements to Markdown
        original_path = Path(filename)
        cleaned_output_file = f"{original_path.stem}_cleaned.md"
        
        markdown_content = ""
        for element in cleaned_elements:
            markdown_content += f"{element.text}\n\n"
        
        Path(cleaned_output_file).write_text(markdown_content)
        print(f"📄 Cleaned version saved as: {cleaned_output_file}")
        
    except Exception as e:
        print(f"❌ Error with cleaning: {e}")

def show_supported_formats():
    """Show supported file formats."""
    print(f"\n📋 Supported File Formats")
    print("=" * 40)
    
    formats = [
        "Text files: .txt",
        "PDFs: .pdf", 
        "Microsoft Office: .docx, .pptx, .xlsx",
        "Images: .jpg, .png, .tiff, .bmp, .heic",
        "Web: .html",
        "Email: .eml, .msg",
        "E-books: .epub",
        "OpenDocument: .odt",
        "Markdown: .md",
        "Rich Text: .rtf",
        "Spreadsheets: .csv, .tsv",
        "ReStructuredText: .rst",
        "Org-mode: .org"
    ]
    
    for fmt in formats:
        print(f"  • {fmt}")

def main():
    """Run the interactive PDF to Markdown conversion."""
    try:
        # Show supported formats
        show_supported_formats()
        
        # Get file from user
        filename = get_user_file()
        
        # Basic partition command
        elements = basic_partition_command(filename)
        
        if elements is None:
            print("❌ Failed to process document. Exiting.")
            sys.exit(1)
        
        # Convert to Markdown
        markdown_file = convert_to_markdown(elements, filename)
        
        if markdown_file:
            print(f"\n🎉 Success! Your document has been converted to: {markdown_file}")
        
        # Ask if user wants advanced options
        show_advanced = input("\n🔧 Show advanced processing options? (y/n): ").strip().lower()
        if show_advanced == 'y':
            advanced_partition_options(filename)
        
        # Ask if user wants cleaning options
        show_cleaning = input("\n🧹 Show cleaning and processing options? (y/n): ").strip().lower()
        if show_cleaning == 'y':
            demonstrate_cleaning_and_processing(filename)
        
        print(f"\n✅ Processing completed successfully!")
        print(f"📁 Original file: {filename}")
        if markdown_file:
            print(f"📄 Markdown output: {markdown_file}")
        
        # Ask if user wants to process another file
        another = input("\n🔄 Process another file? (y/n): ").strip().lower()
        if another == 'y':
            main()  # Recursive call to process another file
        else:
            print("👋 Thanks for using the PDF to Markdown converter!")
        
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 