import shutil
import os

# copy (backup)
shutil.copy("sample.txt", "backup.txt")

# delete safely
if os.path.exists("backup.txt"):
    os.remove("backup.txt")
    print("Deleted")
else:
    print("File not found")