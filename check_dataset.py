import os
tiger_path = "dataset/tiger"
not_tiger_path = "dataset/not_tiger"
tiger_files = os.listdir(tiger_path)
not_tiger_files = os.listdir(not_tiger_path)
print("Tiger images:", len(tiger_files))
print("Not tiger images:", len(not_tiger_files))
