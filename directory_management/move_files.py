import shutil
import os

os.makedirs("dest", exist_ok=True)

# move file
shutil.move("sample.txt", "dest/sample.txt")

# copy back
shutil.copy("dest/sample.txt", "sample_copy.txt")