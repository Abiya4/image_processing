"""
create_sample_image.py
----------------------
This script creates a simple sample image so you don't need to provide your own.
It draws some shapes on a white background and saves it as 'sample.jpg'.

Run this ONCE before running main.py:
    python create_sample_image.py
"""

import numpy as np
import cv2

# ------------------------------------------------------------------
# Step 1: Create a blank white image (500 x 500 pixels, 3 colour channels)
# ------------------------------------------------------------------
image = np.ones((500, 500, 3), dtype=np.uint8) * 255  # 255 = white

# ------------------------------------------------------------------
# Step 2: Draw some shapes so the image has interesting features
# ------------------------------------------------------------------

# Draw a filled blue rectangle
cv2.rectangle(image, (50, 50), (200, 200), (255, 100, 0), thickness=-1)

# Draw a filled green circle
cv2.circle(image, (350, 130), 90, (0, 200, 50), thickness=-1)

# Draw a filled red triangle (polygon)
triangle_points = np.array([[250, 320], [150, 460], [350, 460]], dtype=np.int32)
cv2.fillPoly(image, [triangle_points], (0, 0, 220))

# Draw a yellow ellipse
cv2.ellipse(image, (380, 380), (90, 55), 30, 0, 360, (0, 220, 220), thickness=-1)

# Add some white text
cv2.putText(image, "Sample Image", (130, 490),
            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)

# ------------------------------------------------------------------
# Step 3: Save the image to disk
# ------------------------------------------------------------------
cv2.imwrite("sample.jpg", image)
print("[OK] sample.jpg created successfully!")
print("     Now run:  python main.py")
