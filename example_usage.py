#!/usr/bin/env python3
"""
Comprehensive example demonstrating unstructured-io capabilities.
This script shows how to process different types of documents.
"""

import sys
from pathlib import Path
from typing import List

def create_sample_documents():
    """Create sample documents for testing."""
    documents = {}
    
    # Sample text document
    documents["sample.txt"] = """Sample Document

This is a sample text document created for testing unstructured-io.

It contains multiple paragraphs and demonstrates basic text processing capabilities.

The unstructured-io library can process various document formats including:
- Plain text files (.txt)
- PDF documents (.pdf)
- Microsoft Office documents (.docx, .pptx, .xlsx)
- HTML files (.html)
- Email files (.eml, .msg)
- And many more!

This document will be processed to extract structured information."""
    
    # Sample HTML document
    documents["sample.html"] = """<!DOCTYPE html>
<html>
<head>
    <title>Sample HTML Document</title>
</head>
<body>
    <h1>Sample HTML Document</h1>
    <p>This is a sample HTML document for testing unstructured-io.</p>
    <p>It contains structured HTML elements that will be processed.</p>
    <ul>
        <li>List item 1</li>
        <li>List item 2</li>
        <li>List item 3</li>
    </ul>
</body>
</html>"""
    
    # Create the documents
    for filename, content in documents.items():
        Path(filename).write_text(content)
        print(f"📄 Created {filename}")
    
    return list(documents.keys())

def process_documents(filenames: List[str]):
    """Process documents using unstructured-io."""
    from unstructured.partition.auto import partition
    from unstructured.documents.elements import Text, Title, NarrativeText, ListItem
    
    print("\n🔍 Processing documents...")
    print("=" * 50)
    
    for filename in filenames:
        print(f"\n📋 Processing: {filename}")
        print("-" * 30)
        
        try:
            # Partition the document
            elements = partition(filename)
            
            print(f"Found {len(elements)} elements:")
            
            for i, element in enumerate(elements, 1):
                element_type = type(element).__name__
                text_preview = element.text[:100] + "..." if len(element.text) > 100 else element.text
                
                print(f"  {i}. [{element_type}] {text_preview}")
                
                # Show metadata if available
                if hasattr(element, 'metadata') and element.metadata:
                    print(f"     Metadata: {element.metadata}")
        
        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")

def demonstrate_cleaning():
    """Demonstrate document cleaning capabilities."""
    from unstructured.cleaners.core import clean_extra_whitespace, clean_bullets
    
    print("\n🧹 Document Cleaning Examples")
    print("=" * 50)
    
    sample_text = """
    This    text    has    extra    whitespace.
    
    • Bullet point 1
    • Bullet point 2
    • Bullet point 3
    """
    
    print("Original text:")
    print(repr(sample_text))
    
    # Clean extra whitespace
    cleaned_text = clean_extra_whitespace(sample_text)
    print("\nAfter cleaning extra whitespace:")
    print(repr(cleaned_text))
    
    # Clean bullets
    cleaned_bullets = clean_bullets(sample_text)
    print("\nAfter cleaning bullets:")
    print(repr(cleaned_bullets))

def demonstrate_chunking():
    """Demonstrate text chunking capabilities."""
    from unstructured.partition.auto import partition
    from unstructured.chunking.title import chunk_by_title
    
    print("\n✂️  Document Chunking Examples")
    print("=" * 50)
    
    # Create a document with titles
    chunking_doc = """# Introduction
This is the introduction section of our document.

# Main Content
This is the main content section with multiple paragraphs.

It contains important information that should be processed together.

# Conclusion
This is the conclusion section."""
    
    Path("chunking_test.txt").write_text(chunking_doc)
    
    # Partition the document
    elements = partition("chunking_test.txt")
    
    # Chunk by title
    chunks = chunk_by_title(elements)
    
    print(f"Original document had {len(elements)} elements")
    print(f"After chunking by title: {len(chunks)} chunks")
    
    for i, chunk in enumerate(chunks, 1):
        print(f"\nChunk {i}:")
        print(f"  Text: {chunk.text[:100]}...")
        print(f"  Metadata: {chunk.metadata}")
    
    # Clean up
    Path("chunking_test.txt").unlink()

def main():
    """Run the comprehensive example."""
    print("🚀 Unstructured-IO Comprehensive Example")
    print("=" * 60)
    
    try:
        # Create sample documents
        print("📝 Creating sample documents...")
        filenames = create_sample_documents()
        
        # Process documents
        process_documents(filenames)
        
        # Demonstrate cleaning
        demonstrate_cleaning()
        
        # Demonstrate chunking
        demonstrate_chunking()
        
        # Clean up sample documents
        print("\n🧹 Cleaning up sample documents...")
        for filename in filenames:
            Path(filename).unlink()
            print(f"  Deleted {filename}")
        
        print("\n✅ Example completed successfully!")
        print("\n💡 Key Features Demonstrated:")
        print("- Document partitioning")
        print("- Element extraction")
        print("- Text cleaning")
        print("- Document chunking")
        print("- Metadata handling")
        
    except Exception as e:
        print(f"❌ Error running example: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 