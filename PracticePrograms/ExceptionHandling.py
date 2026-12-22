try:
    number_of_items = int(input("How many items?"))
    total_price = 200 * number_of_items
    average_price = total_price / number_of_items
    print("Avg price:", average_price)

except Exception:
    print("You cannot order 0 items:")

print("Next Order")