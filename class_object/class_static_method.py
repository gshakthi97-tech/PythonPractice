# class Math:

#     @staticmethod
#     def add(a, b):
#         return a + b
    
# print(Math.add(10, 5))


class Employee:

    company = "Facebook"

    @staticmethod
    def try_change_company(new_name):
        company = new_name
    

Employee.try_change_company("Meta")
print("After changing the name:", Employee.company)