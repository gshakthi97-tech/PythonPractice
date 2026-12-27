#count missing values

def count_missing(data):
    count=0

    for value in data:
        if value is None or value =="":
            count+=1

    return count

data = ["John", "", "David",None,"Maya","", None, None]
print(count_missing(data))