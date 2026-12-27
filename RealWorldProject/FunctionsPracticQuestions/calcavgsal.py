#calculate average salary

def avg_sal(salary):
    if not salary:
        return 0
    return sum(salary)/len(salary)

salary=[1000, 3000, 4000, 5000, 299]

print(avg_sal(salary))