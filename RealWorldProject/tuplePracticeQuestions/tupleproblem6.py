# convert tuple to list, update a value and convert back

emp_names = ("Shakhti", "Maya", "Rishav", "Ajay", "Moshik")

#converting
emp_list=list(emp_names)

#updating
emp_list[1] = "Ravi"

#converting back
emp_names = tuple(emp_list)

print(emp_names)