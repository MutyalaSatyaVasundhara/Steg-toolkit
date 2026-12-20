# Multi-Format Steganography and Digital Forensics Toolkit

## 📌 Project Overview

The Multi-Format Steganography and Digital Forensics Toolkit is a plugin-based Python application designed to analyze media files and perform steganography operations.

The toolkit automatically detects the file format and selects the appropriate plugin for analysis and processing.

The project is designed using a **plugin architecture**, allowing support for additional file formats to be added without modifying the core application.

## 🎯 Objectives

- Automatically detect the format of an input file.
- Dynamically select the appropriate format plugin.
- Analyze media file properties.
- Detect potential hidden information using LSB analysis.
- Embed secret messages into supported media files.
- Extract hidden messages from supported media files.
- Provide an extensible architecture for adding future format plugins.

## 🏗️ Project Structure

```text
steg-toolkit/
│
├── core/
│   ├── __init__.py
│   └── plugin_manager.py
│
├── plugins/
│   ├── __init__.py
│   ├── png_plugin.py
│   └── jpeg_plugin.py
│
├── tests/
│   └── test_png.py
│
├── samples/
│   ├── image.png
│   └── image.jpg
│
├── create_test_image.py
├── main.py
├── requirements.txt
└── README.md
```

## ⚙️ Current Features

### Format Detection

The toolkit detects the input file format and automatically selects the corresponding plugin.

Example:

```text
Detected Format: png
Format Plugin: png
```

### PNG Analysis

The PNG plugin currently provides:

- Image format
- Color mode
- Width and height
- Number of channels
- File size
- PNG chunk analysis
- Trailing data detection
- LSB analysis

### PNG LSB Analysis

The toolkit analyzes the least significant bits of image channels and reports their distribution.

This can help identify unusual LSB patterns that may indicate possible hidden information.

### PNG Steganography

The PNG plugin currently supports:

- Embedding a secret message
- Extracting an embedded secret message

Example:

```text
Message embedded successfully!

Extracted message:
This is my secret message: I am testing on a PNG file.
```

### JPEG Analysis

JPEG files can currently be detected and analyzed.

The JPEG plugin provides information such as:

- Image format
- Color mode
- Width and height
- Number of channels
- File size
- JPEG-specific analysis

JPEG embedding and extraction are planned as future development.

## 🔌 Plugin Architecture

The project separates the core application from individual file-format plugins.

The core plugin manager is responsible for:

1. Discovering available plugins.
2. Registering plugins.
3. Detecting the required plugin based on file format.
4. Invoking the appropriate plugin functionality.

This makes the toolkit extensible.

For example, future plugins can be added for:

```text
PNG
JPEG
Audio
Video
PDF
Other supported formats
```

without requiring major changes to the core application.

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/MutyalaSatyaVasundhara/Steg-toolkit.git
cd steg-toolkit
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the toolkit

```bash
python main.py
```

## 🧪 Testing

The project contains tests under the `tests/` directory.

Example:

```bash
python tests/test_png.py
```

## 🔮 Future Development

Planned improvements include:

- JPEG message embedding and extraction
- Audio steganography
- Video steganography
- Additional metadata analysis
- Additional file-format plugins
- More automated tests
- Improved command-line interface
- Enhanced forensic analysis capabilities

## 👩‍💻 Project Status

This project is currently under development.

### Completed

- Plugin-based architecture
- Dynamic plugin registration
- PNG analysis
- PNG LSB analysis
- PNG embedding
- PNG extraction
- JPEG analysis

### In Progress / Planned

- JPEG embedding and extraction
- Audio support
- Video support
- Additional forensic analysis features