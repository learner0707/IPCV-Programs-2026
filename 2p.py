import cv2
import numpy as np

# 1. Load and Resize Original (to keep the final window small)
image = cv2.imread('sample_image.jpg')
# Resize to 300x300 or similar so the 2x2 grid isn't huge
image = cv2.resize(image, (400, 300)) 
rows, cols = image.shape[:2]

# --- 2. PERFORM TRANSFORMATIONS ---

# Translation
M_t = np.float32([[1, 0, 50], [0, 1, 30]])
translated = cv2.warpAffine(image, M_t, (cols, rows))

# Rotation
center = (cols // 2, rows // 2)
M_r = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(image, M_r, (cols, rows))

# Scaling (Resize up then back down to maintain grid size)
scaled_up = cv2.resize(image, None, fx=1.5, fy=1.5)
scaled = cv2.resize(scaled_up, (cols, rows))

# --- 3. CREATE SPACING AND STACK ---
space = 10
color = [255, 255, 255] # White border

# Adding borders to create the "cross" gap
img_tl = cv2.copyMakeBorder(image, 0, space, 0, space, cv2.BORDER_CONSTANT, value=color)
img_tr = cv2.copyMakeBorder(translated, 0, space, space, 0, cv2.BORDER_CONSTANT, value=color)
img_bl = cv2.copyMakeBorder(rotated, space, 0, 0, space, cv2.BORDER_CONSTANT, value=color)
img_br = cv2.copyMakeBorder(scaled, space, 0, space, 0, cv2.BORDER_CONSTANT, value=color)

# Stack them!
top_row = np.hstack((img_tl, img_tr))
bottom_row = np.hstack((img_bl, img_br))
final_grid = np.vstack((top_row, bottom_row))

# --- 4. DISPLAY ---
cv2.imshow('Final 4-Quadrant Transformations', final_grid)
cv2.waitKey(0)
cv2.destroyAllWindows()