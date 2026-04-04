import os
import shutil
import sys
from static_copier import copy_static_to_public, reset_public_directory
from page_generator import generate_pages_recursive


def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    static_path = "./static"
    public_path = "./docs"
    content_path = "./content"
    template_path = "./template.html"

    print("Cleaning public directory...")
    reset_public_directory(public_path)

    print("Copying static files to public directory...")
    copy_static_to_public(static_path, public_path)

    print(f"Generating pages with basepath: {basepath}...")
    generate_pages_recursive(
        content_path, template_path, public_path, basepath)


if __name__ == "__main__":
    main()
