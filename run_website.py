#!/usr/bin/env python3
"""
Run the Mock Vulnerable Website
This script starts the Flask development server for the vulnerable mock website.
"""

import os
import sys

# Add the mock_website directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'mock_website'))

# Change to mock_website directory for template finding
os.chdir(os.path.join(os.path.dirname(__file__), 'mock_website'))

from app import app, init_db

if __name__ == '__main__':
    print("=" * 50)
    print("   MOCK VULNERABLE WEBSITE")
    print("   For Educational Purposes Only!")
    print("=" * 50)
    print()
    print("Starting server at: http://127.0.0.1:5000")
    print("Press Ctrl+C to stop")
    print("-" * 50)

    # Initialize database
    with app.app_context():
        init_db()

    # Run the Flask app
    app.run(debug=False, host='127.0.0.1', port=5000)
