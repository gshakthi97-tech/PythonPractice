with open("C:\Users\Deepa\OneDrive\ドキュメント\PythonPractise\class_object\file.txt") as f:
    while True:
        line = f.readline()
        if not line:
            break
        if "ERROR" in line:
            print("Found Error:", line.strip())