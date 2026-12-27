#remove duplicate

def remove_duplicate(numbers):
    return(dict.fromkeys(numbers))

numbers = [10, 20, 30, 10, 40, 40, 10]

print(remove_duplicate(numbers))