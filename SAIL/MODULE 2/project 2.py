import os
from pathlib import Path
from PIL import Image
import shutil

# Supported image formats
IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']

def is_image_file(file_path):
    return file_path.suffix.lower() in IMAGE_EXTENSIONS

def prompt_for_dimensions():
    print(" Enter the dimensions to resize all images:")
    while True:
        try:
            width = int(input(" Width (px): "))
            height = int(input(" Height (px): "))
            return (width, height)
        except ValueError:
            print("Please enter valid numbers.")

def resize_and_organize_images(input_folder, output_folder, size):
    if output_folder.exists():
        try:
            shutil.rmtree(output_folder)
        except PermissionError:
            print(f"Cannot delete '{output_folder}' — it might be open. Close and re-run.")
            return
    output_folder.mkdir()

    image_files = [f for f in input_folder.iterdir() if f.is_file() and is_image_file(f)]

    if not image_files:
        print(" No image files found in 'New_Image' folder.")
        return

    print(f" Found {len(image_files)} image(s). Resizing...")

    for image_path in image_files:
        ext = image_path.suffix.lower().lstrip('.')  # Get 'jpg', 'png', etc.
        format_folder = output_folder / ext
        format_folder.mkdir(exist_ok=True)

        output_path = format_folder / image_path.name

        try:
            with Image.open(image_path) as img:
                img = img.convert("RGB")
                img = img.resize(size)
                img.save(output_path)
            print(f"Saved: {output_path.name} → {format_folder}")
        except Exception as e:
            print(f"Failed to process {image_path.name}: {e}")

    print(f"\n Done! Resized images saved in: {output_folder}")

def main():
    print("Image Resizer & Organizer")
    current_folder = Path(__file__).resolve().parent
    input_folder = current_folder / "New_Image"
    output_folder = current_folder / "ResizedImages"

    if not input_folder.exists():
        print(f" Folder not found: {input_folder}")
        return

    size = prompt_for_dimensions()
    resize_and_organize_images(input_folder, output_folder, size)

if __name__ == "__main__":
    main()


# Supported image extensions
IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']

def is_image(file: Path):
    return file.suffix.lower() in IMAGE_EXTENSIONS

def copy_images_by_extension(source_folder, destination_folder):
    source = Path(source_folder)
    destination = Path(destination_folder)

    if not source.exists():
        print(f" Source folder does not exist: {source}")
        return

    # Create destination folder if not exists
    destination.mkdir(parents=True, exist_ok=True)

    # Get all files in source
    files = [f for f in source.iterdir() if f.is_file() and is_image(f)]

    if not files:
        print("No image files found in the source folder.")
        return

    for file in files:
        ext = file.suffix.lower().lstrip('.')  # e.g., 'jpg'
        ext_folder = destination / ext
        ext_folder.mkdir(exist_ok=True)

        dest_file_path = ext_folder / file.name
        shutil.copy2(file, dest_file_path)

        print(f"Copied {file.name} → {ext_folder}")

    print(f"\n🎉 Done! Images copied and sorted into: {destination}")

def main():
    print("Copy & Organize Images by Extension")

    base_dir = Path(__file__).resolve().parent
    source_folder = base_dir / "New_Image"
    destination_folder = base_dir / "ResizedImages"

    copy_images_by_extension(source_folder, destination_folder)

if __name__ == "__main__":
    main()
