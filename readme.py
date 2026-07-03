import os
import re

folder = r"G:\Python"   # thay bằng đường dẫn thư mục của bạn

for filename in os.listdir(folder):
    match = re.match(r'Bai(\d+)\.py$', filename)
    if match:
        number = int(match.group(1))
        new_name = f"Bai{number:02d}.py"
        os.rename(
            os.path.join(folder, filename),
            os.path.join(folder, new_name)
        )
        print(f"{filename} -> {new_name}")