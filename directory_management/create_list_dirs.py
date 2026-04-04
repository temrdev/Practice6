import os

# create nested directories
os.makedirs("test_dir/sub_dir", exist_ok=True)

# list files and folders
for item in os.listdir("test_dir"):
    print(item)