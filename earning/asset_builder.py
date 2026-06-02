import zipfile
import os
import json

class AssetBuilder:
    """Notion template & code boilerplate generator with zip archiver."""
    def __init__(self, output_dir="output_assets"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_code_boilerplate(self, project_name: str, files: dict):
        project_dir = os.path.join(self.output_dir, project_name)
        os.makedirs(project_dir, exist_ok=True)

        for filename, content in files.items():
            filepath = os.path.join(project_dir, filename)
            with open(filepath, "w") as f:
                f.write(content)

        return project_dir

    def create_zip_archive(self, source_dir: str, output_filename: str):
        zip_path = os.path.join(self.output_dir, output_filename)
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, _, files in os.walk(source_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, source_dir)
                    zipf.write(file_path, arcname)
        return zip_path

    def generate_gumroad_copy(self, product_name: str, description: str):
        # Implementation could be expanded to use LLM model
        copy = f"# {product_name}\n\n{description}\n\nBuy now!"

        copy_path = os.path.join(self.output_dir, f"{product_name}_sales_copy.md")
        with open(copy_path, "w") as f:
            f.write(copy)
        return copy_path
