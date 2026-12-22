class Employee:
    company_name = "MyC"

    @classmethod
    def change_company(cls, new_name):
        cls.company_name = new_name

Employee.change_company("YouC")
print(Employee.company_name)