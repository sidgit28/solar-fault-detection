import os

data_path = "data"
for root, dirs, files in os.walk(data_path):
    print(root, "->", len(files), "files")