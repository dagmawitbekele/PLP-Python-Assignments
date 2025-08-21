first_num = int(input("Please input your first number: "))
second_num = int(input("Please input your second number: "))
math_operation = input("Which calculation do you want to make (+, *, %, -, /): ")

if math_operation == "+":
    print(first_num + second_num)
elif math_operation == "*":
    print(first_num * second_num)
elif math_operation == "-":
    print(first_num - second_num)
elif math_operation == "/":
    print(first_num / second_num)
elif math_operation == "%":
    print(first_num % second_num)
else:
    print("Please choose the correct mathematical operation.")
