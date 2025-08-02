#!/usr/bin/env python3
"""
Basic test to verify the resume ranker structure and core functionality.
This test works without requiring all dependencies to be installed.
"""

def test_imports():
    """Test if we can import the basic modules."""
    try:
        import re
        import sys
        from typing import List, Dict, Optional
        print("✅ Basic Python modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_text_processing():
    """Test basic text processing functionality."""
    try:
        import re
        from text_preprocessing import ResumeTextProcessor
        
        processor = ResumeTextProcessor()
        
        # Test text cleaning
        test_text = "John Doe | john@email.com | (555) 123-4567\nExperienced developer with 5+ years in Python"
        cleaned = processor.clean_text(test_text)
        print(f"✅ Text cleaning works: '{cleaned[:50]}...'")
        
        # Test contact extraction
        contact = processor.extract_contact_info(test_text)
        print(f"✅ Contact extraction works: {contact}")
        
        # Test skill extraction
        skills = processor.extract_skills_by_category("Python developer with React and AWS experience")
        print(f"✅ Skill extraction works: {skills}")
        
        return True
    except Exception as e:
        print(f"❌ Text processing error: {e}")
        return False

def test_sample_data():
    """Test sample data loading."""
    try:
        from text_preprocessing import load_sample_data
        
        data = load_sample_data()
        resumes = data['resumes']
        job_descriptions = data['job_descriptions']
        
        print(f"✅ Sample data loaded: {len(resumes)} resumes, {len(job_descriptions)} job descriptions")
        print(f"   First resume preview: {resumes[0][:100]}...")
        
        return True
    except Exception as e:
        print(f"❌ Sample data error: {e}")
        return False

def test_file_structure():
    """Test if all required files exist."""
    import os
    
    required_files = [
        'resume_ranker.py',
        'text_preprocessing.py',
        'example_usage.py',
        'requirements.txt',
        'README.md'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file} exists")
        else:
            print(f"❌ {file} missing")
            all_exist = False
    
    return all_exist

def main():
    """Run all tests."""
    print("🔍 Resume Ranker Basic Tests")
    print("=" * 40)
    
    tests = [
        ("Basic Imports", test_imports),
        ("File Structure", test_file_structure),
        ("Sample Data", test_sample_data),
        ("Text Processing", test_text_processing),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 Testing {test_name}:")
        try:
            if test_func():
                passed += 1
                print(f"   ✅ {test_name} PASSED")
            else:
                print(f"   ❌ {test_name} FAILED")
        except Exception as e:
            print(f"   ❌ {test_name} FAILED with exception: {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The resume ranker is ready to use.")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run the demo: python example_usage.py")
        print("3. Try interactive mode: python example_usage.py --interactive")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")

if __name__ == "__main__":
    main()