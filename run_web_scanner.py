#!/usr/bin/env python3
"""
Run the Web-based Vulnerability Scanner
This script starts the beautiful web interface for the scanner.
"""

import os
import sys

# Add the scanner_web directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scanner_web'))

# Change to scanner_web directory for template finding
os.chdir(os.path.join(os.path.dirname(__file__), 'scanner_web'))

from app import app

if __name__ == '__main__':
    print()
    print("=" * 55)
    print("   VULNSCANNER - Web Vulnerability Scanner")
    print("   Beautiful Web Interface")
    print("=" * 55)
    print()
    print("   Open in browser: http://127.0.0.1:8080")
    print()
    print("   Make sure the mock website is running on port 5000!")
    print("   Run: python run_website.py")
    print()
    print("-" * 55)
    print()

    app.run(debug=False, host='127.0.0.1', port=8080)
