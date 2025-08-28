def calculate_discount(price, discount_percent):
    if discount_percent<=20:
        Final_Price=price-(price*discount_percent/100)
        return Final_Price
    else:
        return price
price=float(input("please enter the original price: "))
discount_percent=float(input("Please Enter the discount: "))
Final_price=calculate_discount(price,discount_percent)
print("The price of these item is: ", Final_price)
