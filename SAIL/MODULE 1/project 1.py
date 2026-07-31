import os
from PIL import Image  # type: ignore

def resize_images_in_folder(source_folder, destination_folder, new_width, new_height, suffix="_resized"):
    # Create destination folder if it doesn't exist
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    # Supported image formats
    supported_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif')

    for filename in os.listdir(source_folder):
        if filename.lower().endswith(supported_extensions):
            input_path = os.path.join(source_folder, filename)

            # Split filename and extension to add suffix
            name, ext = os.path.splitext(filename)
            output_filename = f"{name}{suffix}{ext}"
            output_path = os.path.join(destination_folder, output_filename)

            try:
                with Image.open(input_path) as img:
                    print(f"Processing {filename} | Original size: {img.size}")

                    resized_img = img.resize((new_width, new_height))
                    resized_img.save(output_path)

                    print(f"Saved resized image as: {output_filename}")
            except Exception as e:
                print(f"Error processing {filename}: {e}")

# Main script
if __name__ == "__main__":
    source_folder = r"C:\Users\HP\OneDrive\Desktop\SAIL\SAIL\Project1\Image"          # Folder with original images
    destination_folder = r"C:\Users\HP\OneDrive\Desktop\SAIL\SAIL\Project1\New_Image" # Folder to save resized images
    width = 600
    height = 600

    resize_images_in_folder(source_folder, destination_folder, width, height)
