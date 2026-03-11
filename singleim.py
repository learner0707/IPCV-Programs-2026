from PIL import Image

# Define the image filename (make sure it's in the same directory)
image_filename = 'sample_image.jpg'

try:
    # Open the image file
    img = Image.open(image_filename)

    # Display the image using your system's default image viewer
    print(f"Loading image: {image_filename}")
    print(f"Format: {img.format}, Size: {img.size}, Mode: {img.mode}")
    img.show()

    # Optional: close the image file
    img.close()

except IOError:
    print(f"Error: Could not open or find the image file '{image_filename}'.")
    print("Please check the file path and name.")
