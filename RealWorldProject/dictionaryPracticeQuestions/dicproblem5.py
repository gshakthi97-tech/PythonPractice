#remvoe particular key

emp_details={
    "name":"Shakthi",
    "id":101,
    "status":"active",
    "depat":"DE",
    "salary":5000
}

emp_details.pop("salary")
print(emp_details)