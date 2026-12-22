# Given monthly salary, calculate annual salary, including a 10% annual bonus.

emp_details=[
    {"emp_name":"Shakthi","emp_id":101, "salary":50000},
    {"emp_name":"Rishav","emp_id":102, "salary":60000},
    {"emp_name":"Deepa","emp_id":103, "salary":70000},
    {"emp_name":"Maya","emp_id":104, "salary":80000},
    {"emp_name":"Moshik","emp_id":105, "salary":90000},
    {"emp_name":"Pramuk","emp_id":106, "salary":10000},
    {"emp_name":"Akanksha","emp_id":107, "salary":20000},
    {"emp_name":"Muthu","emp_id":108, "salary":140000},
]

monthly_salary = 9000

def cal_annual_salary(salary):
    monthly_salary = 9000
    annual_salary = monthly_salary * 10 / 100

    return annual_salary

result = cal_annual_salary(10000)
print(result)