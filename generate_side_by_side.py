import os
from PIL import Image
import numpy as np
import csv

# ========== CONFIG ==========
IMAGE_DIR = "images/Aerial images"
MASK_DIR = "images/SegmentationClass"
SIDE_DIR = "side_by_side"

os.makedirs(SIDE_DIR, exist_ok=True)

# ========== FILES ==========
def get_file_dict(directory, extensions=(".png", ".jpg", ".jpeg")):
    files = [f for f in os.listdir(directory) if f.lower().endswith(extensions)]
    return {os.path.splitext(f)[0]: os.path.join(directory, f) for f in files}

image_dict = get_file_dict(IMAGE_DIR)
mask_dict = get_file_dict(MASK_DIR)

common_keys = list(set(image_dict.keys()) & set(mask_dict.keys()))
common_keys.sort()

print(f"Found {len(common_keys)} images for processing.")

# ========== CSV SETUP ==========
csv_file = open("solar_inventory.csv", "w", newline="")
writer = csv.writer(csv_file)

writer.writerow([
    "Image",
    "Rooftop Area",
    "Usable Area",
    "Solar Capacity (kW)",
    "Efficiency (%)",
    "Category",
    "Viability",
    "CO2 Savings (tons/year)",
    "Annual Energy (units/year)",
    "Installation Cost (INR)",
    "Annual Savings (INR)",
    "Payback Period (years)",
    "Priority",
    "Risk"
])

# ========== SUMMARY VARIABLES ==========
total_capacity = 0
total_energy = 0

# ========== MAIN LOOP ==========
for key in common_keys:
    img_path = image_dict[key]
    mask_path = mask_dict[key]

    # Load image
    img = Image.open(img_path).convert("RGB").resize((512, 512))
    
    # Load mask
    gt_mask = np.array(Image.open(mask_path).convert("L").resize((512, 512)))

    # ===== AREA CALCULATION =====
    rooftop_pixels = np.sum(gt_mask == 255)
    obstruction_pixels = np.sum(gt_mask == 127)
    usable_pixels = rooftop_pixels - obstruction_pixels

    pixel_area = 0.25
    rooftop_area = rooftop_pixels * pixel_area
    usable_area = usable_pixels * pixel_area

    # ===== SOLAR =====
    solar_capacity = usable_area / 10

    # ===== ANALYSIS =====
    efficiency = (usable_area / rooftop_area) * 100 if rooftop_area > 0 else 0

    if solar_capacity < 500:
        category = "Small"
    elif solar_capacity < 1200:
        category = "Medium"
    else:
        category = "Large"

    viability = "Suitable" if usable_area >= 50 else "Not Suitable"

    # ===== ENVIRONMENT =====
    co2_savings = solar_capacity * 1.5
    annual_energy = solar_capacity * 1460

    # ===== ECONOMICS =====
    installation_cost = solar_capacity * 50000
    annual_savings = annual_energy * 6
    payback_years = installation_cost / annual_savings if annual_savings > 0 else 0

    # ===== PRIORITY =====
    if solar_capacity > 1200:
        priority = "High"
    elif solar_capacity > 700:
        priority = "Medium"
    else:
        priority = "Low"

    # ===== RISK =====
    if efficiency < 80:
        risk = "High Obstruction"
    else:
        risk = "Low Obstruction"

    # ===== UPDATE SUMMARY =====
    total_capacity += solar_capacity
    total_energy += annual_energy

    # ===== PRINT =====
    print(f"{key} → Solar: {solar_capacity:.2f} kW | Eff: {efficiency:.2f}% | {category} | {priority}")

    # ===== SAVE CSV =====
    writer.writerow([
        key,
        rooftop_area,
        usable_area,
        solar_capacity,
        efficiency,
        category,
        viability,
        co2_savings,
        annual_energy,
        installation_cost,
        annual_savings,
        payback_years,
        priority,
        risk
    ])

    # ===== VISUALIZATION =====
    gt_color = np.zeros((512, 512, 3), dtype=np.uint8)
    gt_color[gt_mask == 255] = [255, 255, 255]
    gt_color[gt_mask == 127] = [127, 127, 127]

    gt_mask_img = Image.fromarray(gt_color)

    combined = Image.new("RGB", (512*2, 512))
    combined.paste(img, (0, 0))
    combined.paste(gt_mask_img, (512, 0))

    combined.save(os.path.join(SIDE_DIR, f"{key}.png"))

# ========== CLOSE CSV ==========
csv_file.close()

# ========== SUMMARY OUTPUT ==========
print("\n=== FINAL SUMMARY ===")
print(f"Total Buildings: {len(common_keys)}")
print(f"Total Solar Capacity: {total_capacity:.2f} kW")
print(f"Total Annual Energy: {total_energy:.2f} units")

print("\n✅ Done! Advanced Solar Inventory System Generated.")
