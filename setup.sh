#!/bin/bash
#
# Qwen3-TTS CLI Setup Script
# This script sets up the virtual environment and installs dependencies
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$SCRIPT_DIR/.venv"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}=== Qwen3-TTS CLI Setup ===${NC}"
echo ""

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2 | cut -d'.' -f1,2)
echo -e "${YELLOW}Detected Python version: $PYTHON_VERSION${NC}"

# Create virtual environment
if [ -d "$VENV_DIR" ]; then
    echo -e "${YELLOW}Virtual environment already exists. Recreating...${NC}"
    rm -rf "$VENV_DIR"
fi

echo -e "${YELLOW}Creating virtual environment...${NC}"
python3 -m venv "$VENV_DIR"

# Activate virtual environment
source "$VENV_DIR/bin/activate"

# Upgrade pip
echo -e "${YELLOW}Upgrading pip...${NC}"
pip install --upgrade pip

# Install dependencies
echo -e "${YELLOW}Installing dependencies...${NC}"
pip install -r "$SCRIPT_DIR/requirements.txt"

# Try to install flash-attn (optional, for GPU acceleration)
echo -e "${YELLOW}Attempting to install flash-attn (optional)...${NC}"
pip install flash-attn --no-build-isolation 2>/dev/null || echo -e "${YELLOW}flash-attn not available (this is fine for CPU/MPS)${NC}"

# Make the tts script executable
chmod +x "$SCRIPT_DIR/tts"

echo ""
echo -e "${GREEN}=== Setup Complete! ===${NC}"
echo ""
echo "Usage:"
echo "  1. Add to PATH (optional):"
echo "     export PATH=\"\$PATH:$SCRIPT_DIR\""
echo ""
echo "  2. Or run directly:"
echo "     $SCRIPT_DIR/tts \"Your text here\""
echo ""
echo "Examples:"
echo "  $SCRIPT_DIR/tts \"Hello, world!\""
echo "  $SCRIPT_DIR/tts \"Hello\" -o output.wav"
echo "  $SCRIPT_DIR/tts \"Hello\" -d ~/Desktop"
echo "  $SCRIPT_DIR/tts \"你好\" -l Chinese"
echo ""
echo -e "${YELLOW}Note: First run will download the model (~3GB)${NC}"
