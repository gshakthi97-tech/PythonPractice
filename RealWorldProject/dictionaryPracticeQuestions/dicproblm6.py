#Find the empl receviing the highest salary

emp_details={
    "shakthi":6000,
    "Rishav":11000,
    "Deepa":9000,
    "maya":10000
}


highest = max(emp_details, key=emp_details.get)

print(highest)
print(emp_details[highest])
