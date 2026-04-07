# adding items to a shopping list
shopping_list = []
items = ["milk" , "bread", "eggs", "butter"]
i = 0
while i < len(items):
    shopping_list.append(items[i])
    print("added" , items[i])
    i += 1
else:
    print("Shopping list complete:", shopping_list)