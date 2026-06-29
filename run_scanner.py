#!/usr/bin/env python3
"""
Run the Vulnerability Scanner
This script runs the vulnerability scanner against the mock website.
"""

import sys
import os

# Add scanner directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scanner'))

from scanner import VulnerabilityScanner

def main():
    """Run the vulnerability scanner"""

    # Default target
    target_url = "http://127.0.0.1:5000"

    # Allow custom URL from command line
    if len(sys.argv) > 1:
        target_url = sys.argv[1]

    print("\n" + "=" * 60)
    print("   WEBSITE VULNERABILITY SCANNER")
    print("   Information Security Project")
    print("=" * 60)
    print(f"\nTarget: {target_url}")
    print("\n⚠️  Make sure the mock website is running first!")
    print("   Run: python run_website.py")
    print("-" * 60)

    input("\nPress Enter to start scanning...")

    # Create scanner instance
    scanner = VulnerabilityScanner(target_url)

    # Run full scan
    scanner.run_full_scan()

if __name__ == "__main__":
    main()
