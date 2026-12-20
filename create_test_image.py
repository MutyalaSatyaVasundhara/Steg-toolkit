from PIL import Image

img = Image.new("RGB", (300,300), "Teal")
img.save("test.png")
print("Test image created")