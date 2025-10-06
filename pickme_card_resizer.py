from PIL import Image
import os

def resize_pickme_cards(input_folder="images", output_folder="converted_images", target_width=720, target_height=1280):
    os.makedirs(output_folder, exist_ok=True)
    
    for filename in os.listdir(input_folder):
        if filename.lower().endswith((".jpg", ".png")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, filename)

            with Image.open(input_path) as img:
                img = img.convert("RGB")

                # Scale by width
                w_percent = target_width / img.width
                new_height = int(img.height * w_percent)
                resized = img.resize((target_width, new_height), Image.LANCZOS)

                # Create black background
                new_image = Image.new("RGB", (target_width, target_height), (0, 0, 0))
                top = (target_height - new_height) // 2
                new_image.paste(resized, (0, top))

                new_image.save(output_path, quality=100, subsampling=0)
                print(f"[OK] {filename} → converted")
        else:
            print(f"[SKIP] {filename} → unsupported format (.jpg & .png only)")

    print(f"[DONE] All images saved to → {output_folder}")


if __name__ == "__main__":
    resize_pickme_cards()