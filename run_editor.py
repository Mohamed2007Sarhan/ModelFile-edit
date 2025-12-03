#!/usr/bin/env python3

"""
Launcher script for the Advanced Ollama Editor
"""

import sys
import os

def main():
    # Add the current directory to Python path
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, current_dir)
    
    try:
        # Import and run the advanced editor
        from advanced_ollama_editor import AdvancedOllamaEditor
        import tkinter as tk
        
        print("Starting Advanced Ollama Editor...")
        root = tk.Tk()
        app = AdvancedOllamaEditor(root)
        root.mainloop()
        
    except ImportError as e:
        print(f"Error importing modules: {e}")
        print("Make sure all required modules are installed.")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()