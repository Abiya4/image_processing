"""
main.py - Beginner Image Processing with OpenCV
================================================
Steps covered:
  1. Load an image
  2. Convert to Grayscale
  3. Apply Gaussian Blur
  4. Canny Edge Detection

All 4 results are shown in ONE window side by side.
They are also saved as image files in the output/ folder.

How to run:
    python main.py

Close the window by pressing any key OR clicking the X button.
"""

import cv2
import numpy as np
import os
import sys

# ------------------------------------------------------------------
# Create an output folder to save the processed images
# ------------------------------------------------------------------
os.makedirs("output", exist_ok=True)

# ------------------------------------------------------------------
# STEP 1 - Load the image
# ------------------------------------------------------------------
print("=" * 50)
print("  OpenCV Beginner Image Processing Demo")
print("=" * 50)

IMAGE_PATH = r"C:\Users\Abiya\Downloads\straw.jpg"   # Change this to use your own photo

original = cv2.imread(IMAGE_PATH)

if original is None:
    print(f"\n[ERROR] Could not load '{IMAGE_PATH}'.")
    print("  Run: python create_sample_image.py   first!\n")
    sys.exit(1)

height, width, channels = original.shape
print(f"\nStep 1 - Image loaded: {IMAGE_PATH}")
print(f"  Size     : {width} x {height} pixels")
print(f"  Channels : {channels}  (Blue, Green, Red)")

cv2.imwrite("output/step1_original.jpg", original)
print("  Saved -> output/step1_original.jpg")


# ------------------------------------------------------------------
# STEP 2 - Convert to Grayscale
# ------------------------------------------------------------------
# Grayscale removes colour info and keeps only brightness.
# Each pixel becomes a single value: 0 (black) to 255 (white).
# ------------------------------------------------------------------
print("\nStep 2 - Converting to Grayscale...")

gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)

print(f"  Original shape  : {original.shape}  (H, W, Channels)")
print(f"  Grayscale shape : {gray.shape}       (H, W)  <- no colour!")

cv2.imwrite("output/step2_grayscale.jpg", gray)
print("  Saved -> output/step2_grayscale.jpg")


# ------------------------------------------------------------------
# STEP 3 - Gaussian Blur
# ------------------------------------------------------------------
# Blur smooths the image by averaging each pixel with its neighbours.
# Larger kernel size = more blurry.
# Must be odd numbers: (3,3), (5,5), (11,11), (21,21) ...
# ------------------------------------------------------------------
print("\nStep 3 - Applying Gaussian Blur...")

BLUR_KERNEL_SIZE = (11, 11)  # Try (3,3) for less blur, (21,21) for more
blurred = cv2.GaussianBlur(gray, BLUR_KERNEL_SIZE, sigmaX=0)

print(f"  Kernel size: {BLUR_KERNEL_SIZE}")
print("  Tip: change to (3,3) for mild blur or (21,21) for heavy blur")

cv2.imwrite("output/step3_blurred.jpg", blurred)
print("  Saved -> output/step3_blurred.jpg")


# ------------------------------------------------------------------
# STEP 4 - Canny Edge Detection
# ------------------------------------------------------------------
# Edges = places where brightness changes sharply (e.g. borders).
# Result is a black image with white lines where edges are found.
#
# threshold1 (low)  = gradients below this -> NOT an edge
# threshold2 (high) = gradients above this -> definitely an edge
# ------------------------------------------------------------------
print("\nStep 4 - Canny Edge Detection...")

LOW_THRESHOLD  = 30   # Lower this to detect more (fainter) edges
HIGH_THRESHOLD = 100  # Lower this to detect more edges too

edges = cv2.Canny(blurred, LOW_THRESHOLD, HIGH_THRESHOLD)

print(f"  Low threshold  : {LOW_THRESHOLD}")
print(f"  High threshold : {HIGH_THRESHOLD}")
print("  Tip: try LOW=10, HIGH=50 to see more edges")

cv2.imwrite("output/step4_edges.jpg", edges)
print("  Saved -> output/step4_edges.jpg")


# ------------------------------------------------------------------
# DISPLAY - Show all 4 steps in ONE combined window
# ------------------------------------------------------------------
# We put all 4 images side by side so you can compare them easily.
# Single-channel (gray) images are converted to 3-channel for joining.
# ------------------------------------------------------------------
print("\nOpening window with all 4 steps...")
print(">> Click on the window, then press any key (or click X) to close.")

# Convert grayscale images to 3 channels so we can join with colour image
gray_bgr   = cv2.cvtColor(gray,    cv2.COLOR_GRAY2BGR)
blur_bgr   = cv2.cvtColor(blurred, cv2.COLOR_GRAY2BGR)
edges_bgr  = cv2.cvtColor(edges,   cv2.COLOR_GRAY2BGR)

# Resize all to same height (they already are, but good practice)
target_h = 400
def resize_to_height(img, h):
    ratio = h / img.shape[0]
    new_w = int(img.shape[1] * ratio)
    return cv2.resize(img, (new_w, h))

orig_r  = resize_to_height(original,  target_h)
gray_r  = resize_to_height(gray_bgr,  target_h)
blur_r  = resize_to_height(blur_bgr,  target_h)
edges_r = resize_to_height(edges_bgr, target_h)

# Join all 4 images horizontally
combined = cv2.hconcat([orig_r, gray_r, blur_r, edges_r])

# Draw a label on each panel
labels = ["1. Original", "2. Grayscale", "3. Blurred", "4. Edges"]
panel_w = combined.shape[1] // 4
for i, label in enumerate(labels):
    x = i * panel_w + 10
    # Black background for text (shadow effect for readability)
    cv2.putText(combined, label, (x + 1, 31),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 3)
    # White text on top
    cv2.putText(combined, label, (x, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

# Draw dividing lines between panels
for i in range(1, 4):
    x = i * panel_w
    cv2.line(combined, (x, 0), (x, target_h), (0, 200, 0), 2)

# Save the combined image too
cv2.imwrite("output/all_steps_combined.jpg", combined)
print("  Saved -> output/all_steps_combined.jpg")

# Show in one window
cv2.imshow("Image Processing Steps - Press any key to close", combined)
cv2.waitKey(0)           # Wait for a key press
cv2.destroyAllWindows()  # Close all windows


# ------------------------------------------------------------------
# Done!
# ------------------------------------------------------------------
print("\n[DONE] All steps completed!")
print("  Check the 'output/' folder for saved images:")
print("    output/step1_original.jpg")
print("    output/step2_grayscale.jpg")
print("    output/step3_blurred.jpg")
print("    output/step4_edges.jpg")
print("    output/all_steps_combined.jpg")
print("\nNow try changing BLUR_KERNEL_SIZE, LOW_THRESHOLD, HIGH_THRESHOLD")
print("and run again to see the difference!\n")
