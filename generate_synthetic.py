import os
from PIL import Image, ImageDraw, ImageFont

target_dir = r"c:\Users\hp\Desktop\mini_project\dataset\sample_signs"
os.makedirs(target_dir, exist_ok=True)

# 1. Stop Sign (Red Octagon - approximate with circle for simplicity)
img_stop = Image.new('RGB', (100, 100), color='white')
draw = ImageDraw.Draw(img_stop)
draw.ellipse([10, 10, 90, 90], fill='red')
img_stop.save(os.path.join(target_dir, "stop.png"))

# 2. Yield Sign (Red Triangle)
img_yield = Image.new('RGB', (100, 100), color='white')
draw = ImageDraw.Draw(img_yield)
draw.polygon([(50, 10), (10, 90), (90, 90)], fill='white', outline='red', width=10)
img_yield.save(os.path.join(target_dir, "yield.png"))

# 3. Speed Limit 50 (White circle with red border)
img_speed = Image.new('RGB', (100, 100), color='white')
draw = ImageDraw.Draw(img_speed)
draw.ellipse([10, 10, 90, 90], fill='white', outline='red', width=10)
img_speed.save(os.path.join(target_dir, "speed_50.png"))

print("Synthetic images generated successfully!")
