from PIL import Image, ImageDraw, ImageFont
import os

# Create a simple test image
img = Image.new('RGB', (640, 480), color='lightblue')
draw = ImageDraw.Draw(img)

# Add some text
try:
    # Try to use default font
    font = ImageFont.load_default()
except:
    font = None

draw.text((320, 240), "Test Classroom Photo", fill='black', anchor="mm", font=font)
draw.text((320, 270), "ClassSnap Demo", fill='darkblue', anchor="mm", font=font)

# Save the test image
img.save('test_classroom.jpg', quality=85)
print("Test image created: test_classroom.jpg")