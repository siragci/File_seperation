"""
The below program Creates 100 random files and sorts the files by their size.
The size of a file is divided 5 and  based on the reminder they are placed 5 different folders.
For more information refer Readme.md 
"""
import os
file_path = os.path.join(r"D:\Leet_Code\File_seperation_size", "test_file.txt")
kb = 1024
file = open(file_path,"w")
with open("file","wb") as f:
    f.truncate(8192)
file_size = os.path.getsize(f)
print(f"the File size: {file_size} bytes")