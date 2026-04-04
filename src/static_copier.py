import os
import shutil


def copy_static_to_public(src, dst):
    if not os.path.exists(dst):
        os.mkdir(dst)

    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)
        
        if os.path.isfile(src_path):
            print(f"Copying file: {src_path} -> {dst_path}")
            shutil.copy(src_path, dst_path)
        else:
            print(f"Creating directory: {dst_path}")
            os.mkdir(dst_path)
            copy_static_to_public(src_path, dst_path)


def reset_public_directory(dst):
    if os.path.exists(dst):
        print(f"Deleting directory: {dst}")
        shutil.rmtree(dst)
    print(f"Creating directory: {dst}")
    os.mkdir(dst)
