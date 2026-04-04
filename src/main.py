import os
import shutil
from static_copier import copy_static_to_public, reset_public_directory
from page_generator import generate_pages_recursive


def main():
    static_path = "./static"
    public_path = "./public"
    content_path = "./content"
    template_path = "./template.html"

    print("Cleaning public directory...")
    reset_public_directory(public_path)

    print("Copying static files to public directory...")
    copy_static_to_public(static_path, public_path)

    print("Generating pages...")
    generate_pages_recursive(content_path, template_path, public_path)


if __name__ == "__main__":
    main()
