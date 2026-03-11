from PIL import Image
import os


script_folder = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_folder)

image_files = ['1.jpg', '2.jpg', '3.jpg', '4.jpg']
print(f"Working in: {os.getcwd()}")

for filename in image_files:
    try:
       
        with Image.open(filename) as img:
            print(f"Processing: {filename}")
            
           
            bw_img = img.convert("L")
            
            
            bw_img.show()
            
            new_filename = "bw_" + filename
            bw_img.save(new_filename)
            print(f"Saved black and white version as: {new_filename}")

    except FileNotFoundError:
       
        print(f"Error: '{filename}' not found. Checking for .jpg...")
        try:
            alt_name = filename.replace(".jpeg", ".jpg")
            with Image.open(alt_name) as img:
               
                bw_img = img.convert("L")
                bw_img.show()
                
                
                new_filename = "bw_" + alt_name
                bw_img.save(new_filename)
                print(f"Saved black and white version as: {new_filename}")
        except:
             print(f"Could not find {filename} or the .jpg version.")

print("All Done!")