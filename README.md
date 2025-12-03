# Ollama Model Editor

A powerful Python application with a sleek, modern GUI for modifying Ollama model files. This tool allows you to:

- View and edit model files
- Create new model versions from your modifications
- Test your models with an integrated chat interface
- Save your changes to new or existing models

## Features

- **Dashboard**: System overview with quick actions and recent activity
- **Model Information**: View detailed information about your Ollama models
- **Model Editor**: Edit model files with syntax highlighting
- **Advanced Editor**: Parameter adjustment and template generation
- **Integrated Chat**: Test your models directly in the application
- **Modern Dark Theme**: Sleek black theme with purple accents for a professional look

## Requirements

- Python 3.x
- Ollama installed and running
- At least one model installed in Ollama

## Installation

1. Ensure Python 3.x is installed on your system
2. Make sure Ollama is installed and running
3. Install a model in Ollama (if you haven't already):
   ```
   ollama run gpt-oss:20b
   ```

## Usage

You can run the application in several ways:

### Method 1: Direct Python execution
```
python advanced_ollama_editor.py
```

Or on Windows:
```
py advanced_ollama_editor.py
```

### Method 2: Using the launcher script
```
python run_editor.py
```

### Method 3: Using the batch file (Windows)
Double-click on `run_editor.bat` or run:
```
run_editor.bat
```

## Advanced Editor

The advanced editor includes additional features:

1. **Parameter Adjustment**: Easily modify model parameters like temperature, top_p, and repeat_penalty
2. **Template Generation**: Generate model templates with common configurations
3. **Model Validation**: Validate your model files for required sections
4. **Syntax Highlighting**: Enhanced syntax highlighting for better readability
5. **Backup Export**: Export model files for backup or sharing

## Customization

The application features a sleek dark theme with purple accents. You can customize the colors by modifying the color variables in the `OllamaModelEditor` class:

```python
# Custom colors for sleek dark theme
self.bg_color = "#121212"
self.fg_color = "#E0E0E0"
self.accent_color = "#BB86FC"
self.button_color = "#3700B3"
self.entry_color = "#333333"
```

## Troubleshooting

If you encounter any issues:

1. Ensure Ollama is running (`ollama serve`)
2. Check that you have at least one model installed (`ollama list`)
3. Make sure Python 3.x is properly installed and accessible from your command line

## License

This project is licensed under the MIT License.