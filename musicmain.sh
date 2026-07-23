#!/bin/bash
# Music Mania - Startup Script for Linux/macOS

echo ""
echo "🎵 Starting Music Mania..."
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+"
    exit 1
fi

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js"
    exit 1
fi

echo "✅ Python and Node.js detected"
echo ""

# Run the Python startup script
python3 musicmain.py
