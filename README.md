# Multi-Format Steganography and Digital Forensics Toolkit

A modular Python-based toolkit for analyzing media files and hiding or extracting secret messages using steganography techniques.

The toolkit is designed using a **plugin-based architecture**, allowing different file formats to be supported independently without modifying the core application.

## Features

- Automatic file format detection
- Plugin-based architecture
- Media file forensic analysis
- Secret message embedding
- Secret message extraction
- LSB-based steganography
- Capacity checking before embedding
- Detection of files without hidden messages
- Error handling for unsupported files and invalid inputs

## Supported File Formats

| Format | Analysis | Embed | Extract |
|---|---|---|---|
| PNG | Yes | Yes | Yes |
| JPEG / JPG | Yes | Yes | Yes |
| WAV | Yes | Yes | Yes |
| MP4 | Yes | Yes | Yes |
| AVI | Yes | Yes | Yes |
| MOV | Yes | Yes | Yes |

## Project Architecture

The project follows a plugin-based architecture.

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
│   ├── jpeg_plugin.py
│   ├── wav_plugin.py
│   └── video_plugin.py
│
├── tests/
│   └── test_png.py
│
├── samples/
│
├── output/
│
├── main.py
├── requirements.txt
└── README.md
```

### How the Plugin System Works

The core application does not need to contain format-specific logic.

Each plugin provides:

- Plugin name
- Supported file formats
- File analysis
- Message embedding
- Message extraction

The `PluginManager` registers the available plugins and selects the appropriate plugin based on the detected file extension.

```text
                    main.py
                       │
                       ▼
                PluginManager
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
      PNG            JPEG            WAV
        │              │              │
        └──────────────┼──────────────┘
                       │
                       ▼
                     Video
```

This makes the system modular and easier to extend with additional formats.

## Forensic Analysis

The toolkit performs different analyses depending on the file type.

### PNG

- Image dimensions
- Color mode
- Number of channels
- File size
- LSB analysis
- PNG signature analysis
- PNG chunk analysis
- Trailing data detection

### JPEG

- Image dimensions
- Color mode
- Number of channels
- File size
- Metadata analysis
- Quantization analysis
- JPEG marker analysis
- Trailing data detection

### WAV

- WAV file analysis
- Audio properties
- Secret message embedding
- Secret message extraction

### Video

- Video properties
- Frame-based analysis
- LSB-based message embedding
- Secret message extraction
- Capacity checking

## Steganography Technique

The toolkit primarily uses **Least Significant Bit (LSB) steganography**.

In LSB steganography, the least significant bit of media data is modified to store secret information.

For example:

```text
Original byte:
10110100

Modified byte:
10110101
```

Only the least significant bit is changed, making the modification difficult to notice visually or audibly.

For video files, LSB data is embedded into the RGB channels of video frames.

## Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd steg-toolkit
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

#### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Toolkit

Run:

```bash
python main.py
```

The application provides the following options:

```text
================================
 Steganography & Forensics Tool
================================

1. Analyze File
2. Embed Secret Message
3. Extract Secret Message
4. Exit
```

## Example Usage

### Analyze a file

Choose:

```text
1. Analyze File
```

Then provide a file path such as:

```text
samples/image.png
```

The toolkit automatically detects the file format and selects the appropriate plugin.

### Embed a secret message

Choose:

```text
2. Embed Secret Message
```

Provide the input file and secret message.

The output is saved in the `output/` directory.

Examples:

```text
output/stego.png
output/stego.jpg
output/stego.wav
output/stego.mp4
```

### Extract a secret message

Choose:

```text
3. Extract Secret Message
```

Provide the stego file path.

The appropriate plugin extracts the hidden message.

## Error Handling

The toolkit includes handling for:

- Missing files
- Unsupported file formats
- Empty secret messages
- Files that cannot be opened
- Messages exceeding file capacity
- Invalid or missing hidden messages
- Video output creation failures

## Limitations

- LSB steganography can be affected by lossy media compression.
- Video processing can require significant processing time for large videos.
- Video steganography currently uses a lossless FFV1 codec for preserving embedded LSB data.
- The current command-line interface is designed primarily for demonstration and testing.
- Advanced statistical steganalysis is not currently implemented.

## Future Improvements

Possible future improvements include:

- GUI-based interface
- Additional image, audio, and video formats
- Advanced steganalysis techniques
- Password-based encryption before embedding
- Stronger message encryption
- Detailed forensic reports
- Improved video processing performance
- Automatic plugin discovery
- More comprehensive automated tests

## Technologies Used

- Python
- Pillow
- OpenCV
- Wave module
- Git & GitHub
- Plugin-based software architecture
- LSB steganography

## Project Status

**Current status: Functional prototype**

The toolkit currently supports analysis, embedding, and extraction for PNG, JPEG, WAV, and common video formats through a modular plugin architecture.