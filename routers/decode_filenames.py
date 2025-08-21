import os
import urllib.parse

folder_path = r"D:\Projects\artale_frontend\public\images"

def generate_unique_filename(base_path, filename):
    name, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename

    while os.path.exists(os.path.join(base_path, new_filename)):
        new_filename = f"{name}_{counter}{ext}"
        counter += 1

    return new_filename

for filename in os.listdir(folder_path):
    decoded_name = urllib.parse.unquote(filename)

    if filename != decoded_name:
        old_path = os.path.join(folder_path, filename)
        new_filename = generate_unique_filename(folder_path, decoded_name)
        new_path = os.path.join(folder_path, new_filename)

        try:
            os.rename(old_path, new_path)
            print(f"✅ 重新命名: {filename} ➜ {new_filename}")
        except Exception as e:
            print(f"❌ 無法重新命名 {filename}: {e}")
