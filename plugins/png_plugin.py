from PIL import Image
import os
import math

class PNGPlugin:
    name = "png"
    def supported_formats(self):
        return["png"]
    def analyze(self, file_path):
        img = Image.open(file_path)

        info = {
            "format": img.format,
            "mode": img.mode,
            "width": img.width,
            "height": img.height,
            "channels": len(img.getbands()),
            "file_size": os.path.getsize(file_path),
            "size": img.size
        }

        print("\nPNG Analysis")
        print("----------------")
        print("Format:", info["format"])
        print("Mode:", info["mode"])
        print("Width:", info["width"])
        print("Height:", info["height"])
        print("Channels:", info["channels"])
        print("File Size:", info["file_size"], "bytes")

        return info

    def lsb_analysis(self, file_path):
        image = Image.open(file_path).convert("RGB")

        pixels = list(image.getdata())

        red_zeros = 0
        red_ones = 0

        green_zeros = 0
        green_ones = 0

        blue_zeros = 0
        blue_ones = 0

        for r, g, b in pixels:

            if r & 1:
                red_ones += 1
            else:
                red_zeros += 1

            if g & 1:
                green_ones += 1
            else:
                green_zeros += 1

            if b & 1:
                blue_ones += 1
            else:
                blue_zeros += 1

        print("\nLSB Analysis")
        print("------------")

        print("Red   -> 0:", red_zeros, "1:", red_ones)
        print("Green -> 0:", green_zeros, "1:", green_ones)
        print("Blue  -> 0:", blue_zeros, "1:", blue_ones)

        total = len(pixels)

        red_percentage = (red_ones / total) * 100
        green_percentage = (green_ones / total) * 100
        blue_percentage = (blue_ones / total) * 100

        print("\nLSB Distribution")
        print("----------------")
        print("Red   :", round(red_percentage, 2), "% ones")
        print("Green :", round(green_percentage, 2), "% ones")
        print("Blue  :", round(blue_percentage, 2), "% ones")

        red_imbalance = abs(red_percentage - 50)
        green_imbalance = abs(green_percentage - 50)
        blue_imbalance = abs(blue_percentage - 50)

        print("\nLSB Imbalance")
        print("------------")
        print("Red   :", round(red_imbalance, 2), "%")
        print("Green :", round(green_imbalance, 2), "%")
        print("Blue  :", round(blue_imbalance, 2), "%")

# 89 50 4E 47 0D 0A 1A 0A these must be the first 8 bits of a PNG file

    def check_signature(self, file_path):
        png_signature = b'\x89PNG\r\n\x1a\n'

        with open(file_path, "rb") as file:
            file_signature = file.read(8)

        if file_signature == png_signature:
            print("\nPNG Signature: Valid")
        else:
            print("\nPNG Signature: Invalid")

    def metadata_analysis(self, file_path):
        image = Image.open(file_path)

        print("\nMetadata Analysis")
        print("-----------------")

        if image.info:
            for key, value in image.info.items():
                print(key, ":", value)
        else:
            print("No metadata found")

# Standard Shannon entropy formula: H = -Σ p(x) log₂ p(x)
    def entropy_analysis(self, file_path): 
        image = Image.open(file_path).convert("L")

        pixels = list(image.getdata())

        total_pixels = len(pixels)

        frequency = {}

        for pixel in pixels:
            if pixel in frequency:
                frequency[pixel] += 1
            else:
                frequency[pixel] = 1

        entropy = 0

        for count in frequency.values():
            probability = count / total_pixels
            entropy -= probability * math.log2(probability)

        print("\nEntropy Analysis")
        print("----------------")
        print("Entropy:", entropy)

    def chunk_analysis(self, file_path):
        print("\nPNG Chunk Analysis")
        print("------------------")

        with open(file_path, "rb") as file:
            file.read(8)

            while True:
                length_bytes = file.read(4)

                if len(length_bytes) < 4:
                    break

                length = int.from_bytes(length_bytes, "big")

                chunk_type = file.read(4).decode("ascii")

                print("Chunk:", chunk_type, "| Size:", length, "bytes")

                file.seek(length + 4, 1)

                if chunk_type == "IEND":
                    break

    def check_trailing_data(self, file_path):
        with open(file_path, "rb") as file:
            data = file.read()

        iend_marker = b"IEND"

        iend_position = data.rfind(iend_marker)

        if iend_position == -1:
            print("\nTrailing Data Check: IEND not found")
            return

        trailing_data = data[iend_position + 4:]

        if len(trailing_data) > 4:
            print("\nTrailing Data Check: Extra data detected")
            print("Extra bytes:", len(trailing_data) - 4)
        else:
            print("\nTrailing Data Check: No extra data detected")

    def embed(self, input_path, output_path, message):
        image = Image.open(input_path).convert("RGB")

        pixels = list(image.getdata())
        message_bytes = message.encode("utf-8")
        message_bytes += b"\0"

        bits = []

        for byte in message_bytes:
            for i in range(7, -1, -1):
                bits.append((byte >> i) & 1)

        if len(bits) > len(pixels) * 3:
            raise ValueError("Message is too large for this image")

        new_pixels = []

        bit_index = 0

        for pixel in pixels:
            r, g, b = pixel

            if bit_index < len(bits):
                r = (r & ~1) | bits[bit_index]
                bit_index += 1

            if bit_index < len(bits):
                g = (g & ~1) | bits[bit_index]
                bit_index += 1

            if bit_index < len(bits):
                b = (b & ~1) | bits[bit_index]
                bit_index += 1

            new_pixels.append((r, g, b))

        image.putdata(new_pixels)

        image.save(output_path)

        print("\nMessage embedded successfully!")


    def extract(self, input_path):
        image = Image.open(input_path).convert("RGB")

        pixels = list(image.getdata())

        bits = []

        for pixel in pixels:
            r, g, b = pixel

            bits.append(r & 1)
            bits.append(g & 1)
            bits.append(b & 1)

        message_bytes = bytearray()

        for i in range(0, len(bits), 8):
            byte_bits = bits[i:i + 8]

            if len(byte_bits) < 8:
                break

            byte = 0

            for bit in byte_bits:
                byte = (byte << 1) | bit

            if byte == 0:
                break

            message_bytes.append(byte)

        message = message_bytes.decode("utf-8")

        print("\nExtracted message:", message)

        return message
