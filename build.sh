#!/bin/bash
pip install pyinstaller
pyinstaller --onefile main.py
mv dist/main dist/todo
echo "Built! Run with: ./dist/todo"
