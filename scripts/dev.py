#!/usr/bin/env python3
import subprocess
import sys

def main():
    print("Starting development server...")
    subprocess.run(["uv", "run", "-m", "app.server"])

if __name__ == "__main__":
    main()
