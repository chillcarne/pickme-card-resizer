# PickMe Card Resizer
A simple Python script to resize and center images for PickMe cards (or any 9:16 format) on a black background.  
By default, it resizes images to **720x1280 pixels**, the size I recommend for PickMe, but you can customize it if needed.

## Features
- Resize `.jpg` and `.png` images.
- Maintain aspect ratio and center the image vertically.
- Automatically fills the background with black if needed.
- Skip unsupported formats with clear console messages.

## Requirements

- Python 3.x
- [Pillow](https://pillow.readthedocs.io/)

Install dependencies:
```bash
pip install -r requirements.txt
```

# Usage
## Run as a script
Place your images in the images/ folder and run:
```bash
python pickme_card_resizer.py
```

## Use as a library
```py
from pickme_card_resizer import resize_pickme_cards

resize_pickme_cards(
    input_folder="images",
    output_folder="converted_images",
    target_width=720,
    target_height=1280
)
```

# Example Output
```bash
[OK] card1.jpg → converted
[SKIP] file.txt → unsupported format (.jpg & .png only)
[DONE] All images saved to → converted_images
```

## Authors
[@Chillcarne](https://github.com/chillcarne/)

## License
This project is licensed under the [MIT License](https://choosealicense.com/licenses/mit/). See the `LICENSE` file for more details.