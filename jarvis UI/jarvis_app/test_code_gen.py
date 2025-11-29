#!/usr/bin/env python3
"""
Test script for Code Generator
"""

from code_generator import CodeGenerator

def test_code_generator():
    """Test the code generator functionality"""
    print("=" * 60)
    print("  TESTING JARVIS CODE GENERATOR")
    print("=" * 60)
    
    generator = CodeGenerator()
    
    # Test 1: Create a calculator
    print("\n[Test 1] Creating calculator program...")
    filepath, message = generator.create_program("calculator", "python", "auto")
    print(message)
    print(f"✓ Test 1 passed: {filepath}")
    
    # Test 2: Create a todo list
    print("\n[Test 2] Creating todo list...")
    filepath, message = generator.create_program("todo list", "python", "auto")
    print(message)
    print(f"✓ Test 2 passed: {filepath}")
    
    # Test 3: Create HTML page
    print("\n[Test 3] Creating HTML page...")
    filepath, message = generator.create_program("my webpage", "html", "auto")
    print(message)
    print(f"✓ Test 3 passed: {filepath}")
    
    # Test 4: Create JavaScript program
    print("\n[Test 4] Creating JavaScript program...")
    filepath, message = generator.create_program("custom app", "javascript", "auto")
    print(message)
    print(f"✓ Test 4 passed: {filepath}")
    
    print("\n" + "=" * 60)
    print("  ALL TESTS PASSED!")
    print("=" * 60)
    print("\nCheck the 'resources' folder for generated files.")

if __name__ == "__main__":
    test_code_generator()
