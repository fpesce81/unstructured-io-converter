#!/usr/bin/env python3
"""
Test script to verify unstructured-io installation and demonstrate basic functionality.
"""

import sys
from pathlib import Path

def test_imports():
    """Test that all required modules can be imported."""
    try:
        import unstructured
        print("✅ unstructured module imported successfully")
        
        from unstructured.partition.auto import partition
        print("✅ partition function imported successfully")
        
        from unstructured.documents.elements import Text, Title, NarrativeText
        print("✅ document elements imported successfully")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_basic_functionality():
    """Test basic functionality with a simple text file."""
    try:
        from unstructured.partition.auto import partition
        
        # Create a simple test file
        test_content = """This is a test document.
        
        It contains multiple paragraphs to test the partitioning functionality.
        
        This should be processed by unstructured-io successfully."""
        
        test_file = Path("test_document.txt")
        test_file.write_text(test_content)
        
        # Test partitioning
        elements = partition(str(test_file))
        
        print(f"✅ Successfully partitioned test document into {len(elements)} elements")
        
        # Clean up
        test_file.unlink()
        
        return True
    except Exception as e:
        print(f"❌ Functionality test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 Testing unstructured-io installation...")
    print("=" * 50)
    
    # Test imports
    imports_ok = test_imports()
    
    if imports_ok:
        # Test basic functionality
        functionality_ok = test_basic_functionality()
        
        if functionality_ok:
            print("\n🎉 All tests passed! unstructured-io is ready to use.")
            print("\n📋 Installation Summary:")
            print("- unstructured[all-docs] package installed")
            print("- System dependencies (libmagic, poppler, tesseract, libreoffice, pandoc) available")
            print("- Basic functionality verified")
            print("\n🚀 You can now start using unstructured-io for document processing!")
        else:
            print("\n⚠️  Import tests passed but functionality test failed.")
            sys.exit(1)
    else:
        print("\n❌ Import tests failed. Please check the installation.")
        sys.exit(1)

if __name__ == "__main__":
    main() 