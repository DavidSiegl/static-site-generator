import os
import shutil
from static_copier import copy_static_to_public, reset_public_directory
from page_generator import generate_page


def main():
    static_path = "./static"
    public_path = "./public"
    content_path = "./content/index.html"
    template_path = "./template.html"
    output_path = "./public/index.html"

    print("Cleaning public directory...")
    reset_public_directory(public_path)

    print("Copying static files to public directory...")
    copy_static_to_public(static_path, public_path)

    print("Generating page...")
    generate_page(content_path, template_path, output_path)


if __name__ == "__main__":
    main()
