import wave

class WAVPlugin:

    name = "wav"

    def supported_formats(self):
        return ["wav"]

    def analyze(self, file_path):

        with wave.open(file_path, "rb") as audio:

            channels = audio.getnchannels()
            sample_width = audio.getsampwidth()
            frame_rate = audio.getframerate()
            frames = audio.getnframes()

        print("\nWAV Analysis")
        print("------------")
        print("Channels:", channels)
        print("Sample Width:", sample_width, "bytes")
        print("Sample Rate:", frame_rate, "Hz")
        print("Frames:", frames)

    def embed(self, input_path, output_path, message):

        with wave.open(input_path, "rb") as audio:

            params = audio.getparams()
            frames = bytearray(audio.readframes(audio.getnframes()))

        message_bytes = message.encode("utf-8") + b"\0"

        bits = []

        for byte in message_bytes:
            for i in range(7, -1, -1):
                bits.append((byte >> i) & 1)

        if len(bits) > len(frames):
            raise ValueError("Message is too large for this WAV file")

        for i, bit in enumerate(bits):
            frames[i] = (frames[i] & 0xfe) | bit

        with wave.open(output_path, "wb") as audio:
            audio.setparams(params)
            audio.writeframes(frames)

        print("\nWAV message embedded successfully!")
        print("Output file:", output_path)

    def extract(self, input_path):

        with wave.open(input_path, "rb") as audio:
            frames = bytearray(audio.readframes(audio.getnframes()))

        bits = []

        for byte in frames:
            bits.append(byte & 1)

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

        print("\nExtracted WAV message:", message)

        return message