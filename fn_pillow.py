from PIL import Image, ImageDraw
def use_pillow():
    img = Image.new('RGB', (100, 100), color='blue'); d = ImageDraw.Draw(img); d.text((10, 10), 'Lab 4', fill=(255, 255, 255)); img.save('pillow_image.png')
    return "Pillow: Зображення збережено як 'pillow_image.png'"