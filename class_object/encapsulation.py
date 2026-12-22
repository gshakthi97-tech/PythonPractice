class Order:
    def __init__(self,customer_name, items, total_amount, discount):
        self.customer_name =customer_name          #public
        self.items = items                              #public
        self.__total_amount = total_amount              #private
        self.__discount = discount                      #private

    def __caculate_final(self):     #privateMethod
        return self.__total_amount - self.__discount
    
    def _get_admin_view(self):  #protected method
        return{
            "Customer": self.customer_name,
            "Items":self.items,
            "TotalAmount":f"{self.__total_amount}",
            "DiscountApplied":f"{self.__discount}",
            "FinalBillAmount":f"{self.__caculate_final}"
        }
    
    def get_customer_view(self):
        return{
            "Customer": self.customer_name,
            "Items": self.items,
            "FinalBill":f"{self.__caculate_final}"
        }
        
class AdminPortal:
    def show_order(self, order):
        return order._get_admin_view()
    
class CustomerPortal:
    def show_order(self,order):
        return order.get_customer_view()
    
order = Order(
    customer_name="Shakthi", 
    items=["Dosa", "coffee"], 
    total_amount=200, 
    discount=50
    )

admin = AdminPortal()
customer = CustomerPortal()

print(admin.show_order(order))
print(customer.show_order(order))