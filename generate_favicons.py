"""
generate_favicons.py
Copies the generated logo PNG into the img/ folder as logo-icon.png,
then generates all favicon sizes from it using a high-quality alpha mask.
"""
from PIL import Image, ImageOps
import os
import sys

# Paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR    = os.path.join(SCRIPT_DIR, "img")
SRC_PNG    = r"C:\Users\Shalani A\.gemini\antigravity-ide\brain\226a5a03-7648-4bcb-b7f6-19fa403c4f27\crisp_logo_1784260986970.png"
LOGO_OUT   = os.path.join(IMG_DIR, "logo-icon.png")

os.makedirs(IMG_DIR, exist_ok=True)

try:
    print("Opening image...")
    # Step 1: Open the source image and convert to grayscale for luminance
    img_gray = Image.open(SRC_PNG).convert("L")
    
    # Step 2: Invert the grayscale image. Now, black parts of the original
    # become white (alpha = 255, fully opaque) and white background becomes black (alpha = 0, transparent).
    alpha_mask = ImageOps.invert(img_gray)
    
    # Optional: adjust contrast slightly to ensure background is perfectly transparent
    # by mapping anything very dark to 0 and very light to 255.
    alpha_mask = alpha_mask.point(lambda p: 0 if p < 20 else (255 if p > 235 else p))

    # Step 3: Create a solid color image for the logo. We'll use the accent color #2563eb (37, 99, 235)
    img_color = Image.new("RGBA", img_gray.size, (37, 99, 235, 255))
    
    # Step 4: Apply the alpha mask to the solid color image.
    img_color.putalpha(alpha_mask)
    
    # Step 5: Crop to bounding box (ignoring pure transparent pixels)
    bbox = img_color.getbbox()
    if bbox:
        img_color = img_color.crop(bbox)
        
    # Step 6: Pad into a square with 10% margin
    max_dim  = max(img_color.width, img_color.height)
    pad      = int(max_dim * 0.10)
    canvas   = max_dim + pad * 2
    square   = Image.new("RGBA", (canvas, canvas), (255, 255, 255, 0))
    offset_x = (canvas - img_color.width)  // 2
    offset_y = (canvas - img_color.height) // 2
    square.paste(img_color, (offset_x, offset_y), img_color)
    
    # Step 7: Save logo-icon.png (high resolution)
    logo_512 = square.resize((512, 512), Image.Resampling.LANCZOS)
    logo_512.save(LOGO_OUT, "PNG")
    print(f"Saved {LOGO_OUT}")
    
    # Step 8: apple-touch-icon.png (180x180) - iOS needs solid background
    apple = Image.new("RGBA", (180, 180), (255, 255, 255, 255))
    logo_180 = square.resize((152, 152), Image.Resampling.LANCZOS)
    apple.paste(logo_180, (14, 14), logo_180)
    apple.save(os.path.join(IMG_DIR, "apple-touch-icon.png"), "PNG")
    print("Saved apple-touch-icon.png")
    
    # Step 9: favicons
    fav32 = square.resize((32, 32), Image.Resampling.LANCZOS)
    fav32.save(os.path.join(IMG_DIR, "favicon-32x32.png"), "PNG")
    print("Saved favicon-32x32.png")
    
    fav16 = square.resize((16, 16), Image.Resampling.LANCZOS)
    fav16.save(os.path.join(IMG_DIR, "favicon-16x16.png"), "PNG")
    print("Saved favicon-16x16.png")
    
    ico_images = [
        square.resize((16, 16),  Image.Resampling.LANCZOS),
        square.resize((32, 32),  Image.Resampling.LANCZOS),
        square.resize((48, 48),  Image.Resampling.LANCZOS),
    ]
    ico_images[0].save(
        os.path.join(IMG_DIR, "favicon.ico"),
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48)],
        append_images=ico_images[1:],
    )
    print("Saved favicon.ico")
    
    print("\nAll favicon assets generated successfully with perfect anti-aliasing!")
except Exception as e:
    print(f"Error occurred: {e}")
