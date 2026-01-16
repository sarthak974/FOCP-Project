print("Beckett Pizza Plaza 4-for-3 Offer")
print("=================================\n")
prices = []
pizza_number = 1
while pizza_number <= 4:
    try:
        price = float(input(f"Enter Price of Pizza #{pizza_number}: "))
        if price <= 0:
            print("Please enter a valid price!")
            continue
        prices.append(price)
        pizza_number += 1
    except ValueError:
        print("Please enter a valid price!")
total_before_discount = sum(prices)
cheapest = min(prices)
order_total = total_before_discount - cheapest
discount_percentage = (cheapest / total_before_discount) * 100
print(f"\nOrder Total is £{order_total:.2f}, a fabulous discount of {int(discount_percentage)}%")
