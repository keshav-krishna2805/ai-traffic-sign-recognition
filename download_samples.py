import urllib.request
import os

target_dir = r"c:\Users\hp\Desktop\mini\sample_signs"
os.makedirs(target_dir, exist_ok=True)

urls = {
    'stop.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/f/f9/STOP_sign.jpg/480px-STOP_sign.jpg',
    'yield.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/1/1c/Yield_sign.svg/480px-Yield_sign.svg.png',
    'speed_50.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/Znak_B-33_%2850%29.svg/480px-Znak_B-33_%2850%29.svg.png'
}

for name, url in urls.items():
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    path = os.path.join(target_dir, name)
    try:
        with urllib.request.urlopen(req) as response:
            with open(path, 'wb') as out_file:
                out_file.write(response.read())
        print(f"Downloaded {name}")
    except Exception as e:
        print(f"Failed to download {name}: {e}")
