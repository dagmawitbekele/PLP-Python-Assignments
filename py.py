my_list = []  # Create an empty list
my_list.extend([10, 20, 30, 40])  # Add 10, 20, 30, 40
my_list.insert(1, 15)  # Insert 15 at second position
list2 = [50, 60, 70]
my_list.extend(list2)  # Extend with another list

my_list.remove(40)  # Remove value 40 (or use pop() if you meant last element)
my_list.sort()  # Sort in ascending order

index_30 = my_list.index(30)  # Find index of 30
print(index_30)
