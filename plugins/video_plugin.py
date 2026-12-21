import cv2


class VideoPlugin:

    name = "video"

    def supported_formats(self):
        return ["mp4", "avi", "mov"]

    def analyze(self, file_path):

        video = cv2.VideoCapture(file_path)

        if not video.isOpened():
            print("Unable to open video.")
            return

        frame_count = int(
            video.get(cv2.CAP_PROP_FRAME_COUNT)
        )

        width = int(
            video.get(cv2.CAP_PROP_FRAME_WIDTH)
        )

        height = int(
            video.get(cv2.CAP_PROP_FRAME_HEIGHT)
        )

        fps = video.get(cv2.CAP_PROP_FPS)

        video.release()

        print("\nVideo Analysis")
        print("--------------")
        print("Width:", width)
        print("Height:", height)
        print("FPS:", fps)
        print("Frames:", frame_count)

    def embed(self, input_path, output_path, message):

        video = cv2.VideoCapture(input_path)

        if not video.isOpened():
            raise ValueError("Unable to open video")

        width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = video.get(cv2.CAP_PROP_FPS)

        total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

        # Each pixel has 3 usable channels: B, G, R
        capacity_bits = total_frames * width * height * 3
        capacity_bytes = capacity_bits // 8

        message_bytes = message.encode("utf-8") + b"\0"

        if len(message_bytes) > capacity_bytes:
            video.release()

            raise ValueError(
                f"Message is too large. "
                f"Maximum capacity is approximately {capacity_bytes} bytes."
            )

        fourcc = cv2.VideoWriter_fourcc(*"FFV1")

        writer = cv2.VideoWriter(
            output_path,
            fourcc,
            fps,
            (width, height)
        )

        if not writer.isOpened():
            video.release()
            raise ValueError("Unable to create output video")

        bits = []

        for byte in message_bytes:

            for i in range(7, -1, -1):

                bits.append((byte >> i) & 1)

        bit_index = 0

        while True:

            ret, frame = video.read()

            if not ret:
                break

            if bit_index < len(bits):

                for y in range(height):

                    for x in range(width):

                        for channel in range(3):

                            if bit_index >= len(bits):
                                break

                            frame[y, x, channel] = (
                                frame[y, x, channel] & 0xFE
                            ) | bits[bit_index]

                            bit_index += 1

                        if bit_index >= len(bits):
                            break

                    if bit_index >= len(bits):
                        break

            writer.write(frame)

        video.release()
        writer.release()

        if bit_index < len(bits):
            raise ValueError("Unable to embed the complete message.")

        print("\nVideo message embedded successfully!")
        print("Output file:", output_path)

    def extract(self, input_path):

        video = cv2.VideoCapture(input_path)

        if not video.isOpened():
            raise ValueError("Unable to open video")

        message_bytes = bytearray()
        byte = 0
        bit_count = 0

        while True:

            ret, frame = video.read()

            if not ret:
                break

            height, width, _ = frame.shape

            for y in range(height):

                for x in range(width):

                    for channel in range(3):

                        bit = int(frame[y, x, channel]) & 1

                        byte = (byte << 1) | bit
                        bit_count += 1

                        if bit_count == 8:

                            if byte == 0:

                                video.release()

                                try:
                                    message = message_bytes.decode("utf-8")

                                    print(
                                        "\nExtracted video message:",
                                        message
                                    )

                                    return message

                                except UnicodeDecodeError:
                                    print(
                                        "\nNo valid hidden message detected."
                                    )

                                    return None

                            message_bytes.append(byte)

                            byte = 0
                            bit_count = 0

        video.release()

        print("\nNo hidden message detected in the video.")

        return None