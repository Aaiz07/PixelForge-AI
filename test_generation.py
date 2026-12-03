
from utils.image_generator import generate_image


prompt = """
A magical futuristic city at night,
glowing neon buildings, flying vehicles,
cinematic lighting, ultra detailed,
vibrant colors, professional digital artwork
"""

try:
    image_path = generate_image(
        prompt,
        "generated_images/first_generation.jpg"
    )

    print("\nSUCCESS!")
    print("Generated image:", image_path)

except Exception as error:
    print("\nERROR:", error)
