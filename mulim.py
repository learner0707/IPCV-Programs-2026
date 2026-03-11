from PIL import Image
import os

# --- ADD THESE LINES TO FIX THE PATH ---
# 1. Get the folder where this script (2.py) is actually located
script_folder = os.path.dirname(os.path.abspath(__file__))
# 2. Tell Python to work inside that folder
os.chdir(script_folder)
# ---------------------------------------

image_files = ['1.jpg', '2.jpg', '3.jpg', '4.jpg']

print(f"Now searching for images in: {os.getcwd()}")

for filename in image_files:
    try:
        with Image.open(filename) as img:
            print(f"Loaded: {filename} | Size: {img.size}")
            img.show()
    except FileNotFoundError:
        # If this still fails, try .jpg instead of .jpeg
        print(f"Error: '{filename}' not found. Trying .jpg version...")
        try:
            alt_name = filename.replace(".jpeg", ".jpg")
            with Image.open(alt_name) as img:
                print(f"Loaded: {alt_name} | Size: {img.size}")
                img.show()
        except:
             print(f"Could not find {filename} or {filename.replace('.jpeg', '.jpg')}")