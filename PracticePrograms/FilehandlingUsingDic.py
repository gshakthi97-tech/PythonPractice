import csv
with open ("input_file.csv", "r") as file:
    lines = file.readlines()
    for line in lines[1:]: #skips header
        columns = line.strip().split(",")
        print(columns[1]) # age columns