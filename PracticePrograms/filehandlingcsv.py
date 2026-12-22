# with open("input_file.csv", "r") as inFile, open("output_file.csv", "w") as outFile:
#     for line in inFile:
#         print(line.strip())
#         outfile.write(line)

import csv

with open("input_file.csv","r") as file:
    reader = csv.DictReader(file,skipinitialspace=True)
    for row in reader:
        print(row["age"])