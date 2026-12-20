from core.plugin_manager import PluginManager
from plugins.png_plugin import PNGPlugin
from plugins.jpeg_plugin import JPEGPlugin
import os


def analyze_file(manager, file_path):

    file_extension = os.path.splitext(file_path)[1].replace(".", "").lower()

    print("\nDetected Format:", file_extension)

    plugin = manager.find_plugin_for_format(file_extension)

    if plugin is None:
        print("Plugin not found.")
        return

    print("Format Plugin:", plugin.name)

    print("\nFile Analysis")
    print("-------------")

    plugin.analyze(file_path)

    if hasattr(plugin, "lsb_analysis"):
        plugin.lsb_analysis(file_path)

    if hasattr(plugin, "check_signature"):
        plugin.check_signature(file_path)

    if hasattr(plugin, "metadata_analysis"):
        plugin.metadata_analysis(file_path)

    if hasattr(plugin, "entropy_analysis"):
        plugin.entropy_analysis(file_path)

    if hasattr(plugin, "chunk_analysis"):
        plugin.chunk_analysis(file_path)

    if hasattr(plugin, "quantization_analysis"):
        plugin.quantization_analysis(file_path)

    if hasattr(plugin, "jpeg_marker_analysis"):
        plugin.jpeg_marker_analysis(file_path)

    if hasattr(plugin, "check_trailing_data"):
        plugin.check_trailing_data(file_path)


def embed_message(manager):

    file_path = input("\nEnter PNG file path: ")

    file_extension = os.path.splitext(file_path)[1].replace(".", "").lower()

    plugin = manager.find_plugin_for_format(file_extension)

    if plugin is None:
        print("Plugin not found.")
        return

    if not hasattr(plugin, "embed"):
        print("Embedding is not supported for this format.")
        return

    message = input("Enter secret message: ")

    output_path = "output/stego.png"

    plugin.embed(file_path, output_path, message)

    print("Output file:", output_path)


def extract_message(manager):

    file_path = input("\nEnter stego PNG file path: ")

    file_extension = os.path.splitext(file_path)[1].replace(".", "").lower()

    plugin = manager.find_plugin_for_format(file_extension)

    if plugin is None:
        print("Plugin not found.")
        return

    if not hasattr(plugin, "extract"):
        print("Extraction is not supported for this format.")
        return

    plugin.extract(file_path)


def main():

    manager = PluginManager()

    png_plugin = PNGPlugin()
    manager.register_plugin(png_plugin)

    jpeg_plugin = JPEGPlugin()
    manager.register_plugin(jpeg_plugin)

    while True:

        print("\n================================")
        print(" Steganography & Forensics Tool")
        print("================================")
        print("1. Analyze File")
        print("2. Embed Secret Message")
        print("3. Extract Secret Message")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            file_path = input("\nEnter the file path: ")

            if not os.path.exists(file_path):
                print("File not found.")
                continue

            analyze_file(manager, file_path)

        elif choice == "2":

            embed_message(manager)

        elif choice == "3":

            extract_message(manager)

        elif choice == "4":

            print("\nExiting tool...")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()