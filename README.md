# AI-Based Rooftop Solar Capacity Estimation System

## Overview
This project estimates rooftop solar capacity using satellite images and deep learning.

It detects rooftops and obstructions, calculates usable area, and estimates solar potential.

---

## Pipeline
Input Image → Segmentation → Area Calculation → Usable Area → Solar Estimation → Output

---

## Features
- Semantic segmentation using U-Net / DeepLabV3+
- Pixel-based area calculation
- Solar capacity estimation
- CSV inventory generation
- Visualization outputs

---

## Results
- 91 buildings processed
- ~146 MW solar capacity
- ~214 million units annual energy

---

## Sample Output

![Output](images/sample_output/1.png)

---

## How to Run

pip3 install -r requirements.txt
python3 generate_side_by_side.py

---

## Tech Stack
Python, PyTorch, NumPy, OpenCV, Matplotlib

---

## Project Architecture

The system follows a complete pipeline:

1. Satellite image input
2. Semantic segmentation
3. Rooftop area calculation
4. Obstruction removal
5. Solar capacity estimation
6. CSV inventory generation
7. Statistical analysis and visualization

---

## Future Scope

- Integration with GIS systems
- Shadow and orientation analysis
- Real-world scaling calibration
- Web deployment for public usage
- Support for city-scale solar planning

---

## Applications

- Urban solar planning
- Smart city development
- Renewable energy analysis
- Large-scale rooftop assessment