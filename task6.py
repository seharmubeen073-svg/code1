#task6
items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]
#which pen was removed first or second
items.remove("pen")
print(items)

#store the popped item and print it with the list after popping it
popped_item = items.pop(2)
#print the popped item and the list
print(popped_item)
print(items)
del items[0]
cleared_items = items.clear()
#print the list and its length after clearing it
print(items)
print(len(items))
