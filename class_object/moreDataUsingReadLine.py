import os

current_folder = os.path.dirname(__file__)
file_path = os.path.join(current_folder, "data.txt")

with open(file_path, "r") as file:
    print(file.readline().strip())


