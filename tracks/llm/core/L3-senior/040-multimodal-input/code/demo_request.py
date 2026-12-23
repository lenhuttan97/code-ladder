from blocks import image_block, png_size, visual_tokens
from make_samples import receipt_png

image = receipt_png()
width, height = png_size(image)
block = image_block(image)
print(f"image: {width}x{height} px, about {visual_tokens(width, height)} visual tokens")
print("block:", block["type"], block["source"]["type"], block["source"]["media_type"])
print("data starts with:", block["source"]["data"][:12])
for size in ((200, 200), (1000, 1000), (1920, 1080)):
    print(f"{size[0]}x{size[1]}: {visual_tokens(*size)} tokens")
