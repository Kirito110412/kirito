import subprocess
import os

class MediaCompiler:
    """FFmpeg slideshow compiler."""
    def __init__(self, output_dir="output_media"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def create_slideshow(self, image_paths: list, output_filename: str, duration: int = 3):
        if not image_paths:
            return "No images provided."

        # Create a text file with list of images for ffmpeg
        list_file_path = os.path.join(self.output_dir, "images_list.txt")
        with open(list_file_path, "w") as f:
            for img in image_paths:
                f.write(f"file '{os.path.abspath(img)}'\n")
                f.write(f"duration {duration}\n")
            # Repeat last image
            f.write(f"file '{os.path.abspath(image_paths[-1])}'\n")

        output_path = os.path.join(self.output_dir, output_filename)

        # FFmpeg command to create video from images
        cmd = [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0",
            "-i", list_file_path, "-vsync", "vfr", "-pix_fmt", "yuv420p", output_path
        ]

        try:
            subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            os.remove(list_file_path)
            return output_path
        except subprocess.CalledProcessError as e:
            return f"FFmpeg error: {e.stderr.decode()}"
        except FileNotFoundError:
            return "FFmpeg not installed."
