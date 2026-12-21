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

    def embed(self, input_path, output_path, message):
        with open(input_path, "rb") as file:
            data = file.read()

        # JPEG must start with SOI marker
        if not data.startswith(b"\xff\xd8"):
            raise ValueError("Invalid JPEG file")

        message_bytes = message.encode("utf-8")

        # JPEG COM marker:
        # FF FE + 2-byte length + message
        segment_length = len(message_bytes) + 2

        if segment_length > 65535:
            raise ValueError("Message is too large for JPEG")

        comment_segment = (
            b"\xff\xfe"
            + segment_length.to_bytes(2, "big")
            + message_bytes
        )

        # Insert comment immediately after JPEG SOI marker
        new_data = data[:2] + comment_segment + data[2:]

        with open(output_path, "wb") as file:
            file.write(new_data)

        print("\nJPEG message embedded successfully!")
        print("Output file:", output_path)


    def extract(self, input_path):
        with open(input_path, "rb") as file:
            data = file.read()

        if not data.startswith(b"\xff\xd8"):
            raise ValueError("Invalid JPEG file")

        position = 2

        while position < len(data) - 1:

            if data[position] != 0xff:
                position += 1
                continue

            marker = data[position + 1]

            # JPEG COM marker
            if marker == 0xfe:

                length = int.from_bytes(
                    data[position + 2:position + 4],
                    "big"
                )

                message_bytes = data[
                    position + 4:
                    position + 2 + length
                ]

                message = message_bytes.decode("utf-8")

                print("\nExtracted JPEG message:", message)

                return message

            # Stop when image data begins
            if marker == 0xda:
                break

            # Standalone markers
            if marker in [0xd8, 0xd9]:
                position += 2
                continue

            if position + 4 > len(data):
                break

            length = int.from_bytes(
                data[position + 2:position + 4],
                "big"
            )

            position += 2 + length

        print("\nNo hidden JPEG message found.")
        return None