from PIL import Image
import os


class JPEGPlugin:
    name = "jpeg"

    def supported_formats(self):
        return ["jpg", "jpeg"]

    def analyze(self, file_path):
        image = Image.open(file_path)

        info = {
            "format": image.format,
            "mode": image.mode,
            "width": image.width,
            "height": image.height,
            "channels": len(image.getbands()),
            "file_size": os.path.getsize(file_path),
            "size": image.size
        }

        print("\nJPEG Analysis")
        print("----------------")
        print("Format:", info["format"])
        print("Mode:", info["mode"])
        print("Width:", info["width"])
        print("Height:", info["height"])
        print("Channels:", info["channels"])
        print("File Size:", info["file_size"], "bytes")

        return info
    def metadata_analysis(self, file_path):
        image = Image.open(file_path)

        print("\nJPEG Metadata Analysis")
        print("----------------------")

        if image.info:
            for key, value in image.info.items():
                print(key, ":", value)
        else:
            print("No metadata found")

    def quantization_analysis(self, file_path):
        image = Image.open(file_path)

        print("\nJPEG Quantization Analysis")
        print("--------------------------")

        if image.quantization:
            print("Quantization tables found:", len(image.quantization))

            for table_number, table in image.quantization.items():
                print(
                    "Table:",
                    table_number,
                    "| Entries:",
                    len(table)
                )
        else:
            print("No quantization tables found")

    def jpeg_marker_analysis(self, file_path):
        print("\nJPEG Marker Analysis")
        print("--------------------")

        with open(file_path, "rb") as file:
            data = file.read()

        if not data.startswith(b"\xff\xd8"):
            print("Invalid JPEG header")
            return

        print("JPEG Start Marker: Valid")

        position = 2

        while position < len(data) - 1:
            if data[position] != 0xFF:
                position += 1
                continue

            marker = data[position + 1]

            if marker == 0xD9:
                print("Marker: FFD9 | EOI (End of Image)")
                break

            if marker == 0xDA:
                print("Marker: FFDA | SOS (Start of Scan)")
                break

            marker_name = f"FF{marker:02X}"

            print("Marker:", marker_name)

            position += 2

            if position + 2 > len(data):
                break

            segment_length = int.from_bytes(
                data[position:position + 2],
                "big"
            )

            position += segment_length

    def check_trailing_data(self, file_path):
        with open(file_path, "rb") as file:
            data = file.read()

        eoi_marker = b"\xff\xd9"
        eoi_position = data.rfind(eoi_marker)

        print("\nJPEG Trailing Data Check")
        print("------------------------")

        if eoi_position == -1:
            print("JPEG EOI marker not found")
            return

        end_position = eoi_position + 2

        if end_position < len(data):
            extra_bytes = len(data) - end_position

            print("Extra data detected")
            print("Extra bytes:", extra_bytes)
        else:
            print("No extra data detected")