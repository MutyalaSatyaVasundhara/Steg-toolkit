def detect_file_type(file_path):

    with open(file_path, "rb") as file:
        header = file.read(32)

    # PNG
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"

    # JPEG
    if header.startswith(b"\xFF\xD8\xFF"):
        return "jpg"

    # GIF
    if header.startswith(b"GIF87a") or header.startswith(b"GIF89a"):
        return "gif"

    # PDF
    if header.startswith(b"%PDF"):
        return "pdf"

    # ZIP
    if header.startswith(b"PK\x03\x04"):
        return "zip"

    # WAV
    # WAV files start with RIFF and contain WAVE at byte 8
    if header.startswith(b"RIFF") and header[8:12] == b"WAVE":
        return "wav"

    # AVI video
    # AVI files also start with RIFF, but contain AVI at byte 8
    if header.startswith(b"RIFF") and header[8:12] == b"AVI ":
        return "avi"

    # MP4 / MOV video
    # "ftyp" normally appears at byte 4
    if header[4:8] == b"ftyp":
        return "mp4"

    return "unknown"