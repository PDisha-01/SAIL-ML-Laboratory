from PIL import Image, ImageEnhance, ImageFilter
import os

# Helper: Display options and get choice
def get_choice(options):
    print("\nChoose an operation:")
    for i, opt in enumerate(options, 1):
        print(f"{i}. {opt}")
    choice = input("Enter your choice (e.g., 1): ")
    return int(choice) if choice.isdigit() and 1 <= int(choice) <= len(options) else None

# Load image from path
def load_image():
    path = input("Enter image path: ").strip('"')
    if not os.path.exists(path):
        print("File not found!")
        exit()
    return Image.open(path)

# Operations
def resize_image(img):
    width = int(input("Enter new width: "))
    height = int(input("Enter new height: "))
    return img.resize((width, height))

def rotate_image(img):
    angle = float(input("Enter angle to rotate (in degrees): "))
    return img.rotate(angle)

def flip_image(img):
    print("1. Horizontal Flip\n2. Vertical Flip")
    choice = input("Choose flip type: ")
    if choice == "1":
        return img.transpose(Image.FLIP_LEFT_RIGHT)
    elif choice == "2":
        return img.transpose(Image.FLIP_TOP_BOTTOM)
    else:
        print("Invalid choice!")
        return img

def convert_color_mode(img):
    print("1. RGB\n2. Grayscale (L)")
    choice = input("Choose color mode: ")
    if choice == "1":
        return img.convert("RGB")
    elif choice == "2":
        return img.convert("L")
    else:
        print("Invalid choice!")
        return img

def adjust_color(img):
    print("1. Brightness\n2. Contrast\n3. Color Balance")
    choice = input("Choose adjustment type: ")
    factor = float(input("Enter enhancement factor (e.g., 1.5 for 50% increase): "))
    img = img.convert("RGB")
    if choice == "1":
        return ImageEnhance.Brightness(img).enhance(factor)
    elif choice == "2":
        return ImageEnhance.Contrast(img).enhance(factor)
    elif choice == "3":
        return ImageEnhance.Color(img).enhance(factor)
    else:
        print("Invalid choice!")
        return img

from PIL import ImageFilter

def apply_filter(img):
    filters = {
        "BLUR": ImageFilter.BLUR,
        "CONTOUR": ImageFilter.CONTOUR,
        "DETAIL": ImageFilter.DETAIL,
        "EDGE_ENHANCE": ImageFilter.EDGE_ENHANCE,
        "SHARPEN": ImageFilter.SHARPEN
    }

    choice = input("Enter filter name (e.g., BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, SHARPEN): ").strip().upper()

    if choice not in filters:
        print(f"Invalid filter choice '{choice}', defaulting to BLUR.")
        filter_to_apply = ImageFilter.BLUR
    else:
        filter_to_apply = filters[choice]

    return img.filter(filter_to_apply)

# Main logic
def main():
    img = load_image()
    operations = [
        "Resize the image",
        "Rotate the image",
        "Flip the image",
        "Convert color mode",
        "Adjust color (brightness/contrast)",
        "Apply filter"
    ]

    while True:
        choice = get_choice(operations)
        if choice == 1:
            img = resize_image(img)
        elif choice == 2:
            img = rotate_image(img)
        elif choice == 3:
            img = flip_image(img)
        elif choice == 4:
            img = convert_color_mode(img)
        elif choice == 5:
            img = adjust_color(img)
        elif choice == 6:
            img = apply_filter(img)

        img.show()  # Show result after each operation

        cont = input("Do you want to apply another operation? (y/n): ").lower()
        if cont != "y":
            break

    # Optionally save
    save = input("Do you want to save the processed image? (y/n): ").lower()
    if save == "y":
        save_path = input("Enter filename to save (e.g., output.jpg): ")
        img.save(save_path)
        print(f" Image saved as {save_path}")

if __name__ == "__main__":
    main()
