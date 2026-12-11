import os
from cryptography.fernet import Fernet

files = []

for file in os.listdir():
    if file == "Stockholm.py" or file == "master.key" or file == "decrypt.py":
        continue
    if os.path.isfile(file):
        files.append(file)

print(files)

