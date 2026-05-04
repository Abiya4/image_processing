# Image Processing with OpenCV — Beginner Project

A simple, well-commented project that introduces the **4 core steps** of image processing using Python and OpenCV.

---

## 📂 Project Structure

```
image_processing/
├── main.py                  # Main script — all 4 processing steps
├── create_sample_image.py   # Creates a sample image to process
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create the sample image
```bash
python create_sample_image.py
```

### 3. Run the main script
```bash
python main.py
```

A series of windows will pop up. **Press any key** to advance to the next step.

> **Tip:** You can also process your own image — just change `IMAGE_PATH = "sample.jpg"` in `main.py` to point to any `.jpg` or `.png` file.

---

## 🧠 What You Learn

| Step | Function Used | What It Does |
|------|---------------|--------------|
| 1 | `cv2.imread()` | Loads an image from disk into a NumPy array |
| 2 | `cv2.cvtColor()` | Converts the 3-channel colour image to a 1-channel grayscale image |
| 3 | `cv2.GaussianBlur()` | Smooths the image by averaging nearby pixels (removes noise) |
| 4 | `cv2.Canny()` | Finds edges — places where brightness changes sharply |

---

## 🎛️ Experiment with Parameters

Try changing these values in `main.py` to see the effect:

```python
BLUR_KERNEL_SIZE = (11, 11)   # → (3,3) for less blur, (21,21) for more
LOW_THRESHOLD    = 30          # → lower value detects more edges
HIGH_THRESHOLD   = 100         # → lower value detects more edges
```

---

## 📖 Key Concepts Explained

### Grayscale
A grayscale image has **one channel** instead of three (Blue, Green, Red).
Each pixel stores a single brightness value from `0` (black) to `255` (white).

### Gaussian Blur
Uses a mathematical bell curve (Gaussian) to blend each pixel with its neighbours.
The **kernel size** controls how many neighbours are included — bigger kernel = blurrier.

### Canny Edge Detection
Edges are boundaries where pixel brightness changes sharply.
Canny uses **two thresholds** to decide if a gradient is strong enough to be an edge.
Lower thresholds → more edges (but more noise too).

---

## ✅ Requirements
- Python 3.8+
- opencv-python
- numpy
