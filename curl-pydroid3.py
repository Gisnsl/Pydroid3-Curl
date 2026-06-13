import os
import requests
import zipfile
import shutil
import sys
import time

url = "https://github.com/Gisnsl/Pydroid3-Curl/releases/download/v8/Pydroid3-curl.zip"
zip_name = "Pydroid3-curl.zip"


def progress_bar(downloaded, total):
    percent = int((downloaded / total) * 100)
    bar = "█" * (percent // 2) + "-" * (50 - (percent // 2))
    sys.stdout.write(f"\rDownloading: [{bar}] {percent}%")
    sys.stdout.flush()


print("Starting download...")

r = requests.get(url, stream=True)
total = int(r.headers.get("content-length", 0))

with open(zip_name, "wb") as f:
    downloaded = 0
    for chunk in r.iter_content(chunk_size=4096):
        if chunk:
            f.write(chunk)
            downloaded += len(chunk)
            progress_bar(downloaded, total)

print("\nDownload completed.")

print("Extracting files", end="")
for _ in range(3):
    time.sleep(0.5)
    print(".", end="")
print()

with zipfile.ZipFile(zip_name, "r") as z:
    z.extractall("curl_extract")

print("Extraction completed.")

pa = os.path.expanduser("~").split("app_HOME")[0] + "files/aarch64-linux-android/bin"
os.makedirs(pa, exist_ok=True)

src = None
for root, dirs, files in os.walk("curl_extract"):
    if "curl" in files:
        src = os.path.join(root, "curl")
        break

if not src:
    print("Error: curl binary not found.")
    exit()

dst = os.path.join(pa, "curl")

print("Installing", end="")
for _ in range(5):
    time.sleep(0.3)
    print(".", end="")
print()

shutil.move(src, dst)
os.chmod(dst, 0o755)

print(f"Installation completed successfully:\n{dst}")