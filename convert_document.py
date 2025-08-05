#!/usr/bin/env python3
"""
Simple document to Markdown converter.
Usage: python convert_document.py [filename]
"""

import sys
import os
from pathlib import Path

def convert_document_to_markdown(filename):
    """Convert a document to Markdown format."""
    try:
        from unstructured.partition.auto import partition
        
        print(f"🔍 Processing: {filename}")
        
        # Partition the document
        elements = partition(filename)
        
        if not elements:
            print("❌ No content found in document.")
            return None
        
        print(f"✅ Extracted {len(elements)} elements")
        
        # Convert to Markdown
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
        
        # Generate output filename
        original_path = Path(filename)
        output_file = f"{original_path.stem}_converted.md"
        
        # Save to file
        Path(output_file).write_text(markdown_content)
        print(f"✅ Converted to: {output_file}")
        
        return output_file
        
    except Exception as e:
        print(f"❌ Error converting document: {e}")
        return None

def main():
    """Main function."""
    if len(sys.argv) > 1:
        # File provided as command line argument
        filename = sys.argv[1]
    else:
        # Interactive mode
        filename = input("📁 Enter document path: ").strip()
    
    # Remove quotes if present
    filename = filename.strip('"\'')
    
    # Check if file exists
    if not os.path.exists(filename):
        print(f"❌ File not found: {filename}")
        sys.exit(1)
    
    # Convert the document
    result = convert_document_to_markdown(filename)
    
    if result:
        print(f"\n🎉 Success! Document converted to: {result}")
    else:
        print("\n❌ Conversion failed.")
        sys.exit(1)

if __name__ == "__main__":
    main() 