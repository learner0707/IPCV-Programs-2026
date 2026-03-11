import cv2
import numpy as np

# Load the image
image = cv2.imread('sample_image.jpg')
h, w, c = image.shape
mid_h, mid_w = h // 2, w // 2

# 1. Slice the quadrants
top_left = image[0:mid_h, 0:mid_w]
top_right = image[0:mid_h, mid_w:w]
bottom_left = image[mid_h:h, 0:mid_w]
bottom_right = image[mid_h:h, mid_w:w]

# 2. Add a border to each quadrant to create "space"
# Arguments: (image, top, bottom, left, right, borderType, value)
border_size = 5
color = [0, 0, 0] # Black color in BGR

tl = cv2.copyMakeBorder(top_left, 0, border_size, 0, border_size, cv2.BORDER_CONSTANT, value=color)
tr = cv2.copyMakeBorder(top_right, 0, border_size, border_size, 0, cv2.BORDER_CONSTANT, value=color)
bl = cv2.copyMakeBorder(bottom_left, border_size, 0, 0, border_size, cv2.BORDER_CONSTANT, value=color)
br = cv2.copyMakeBorder(bottom_right, border_size, 0, border_size, 0, cv2.BORDER_CONSTANT, value=color)

# 3. Stack them into a single window
top_row = np.hstack((tl, tr))
bottom_row = np.hstack((bl, br))
final_output = np.vstack((top_row, bottom_row))

# Display
cv2.imshow('Four Quadrants', final_output)
cv2.waitKey(0)
cv2.destroyAllWindows()