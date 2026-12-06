#task9
#three ways to copy a list
origional = [10, 20, 30]
ref = origional
#c1 with copy c2 with list constructor c3 with slicing
copy = origional.copy()
list_copy = list(origional)
sliced_copy = origional[:]
#append 40 to origional and set ref[0] = 99 print the five list which one change and why
origional.append(40)
ref[0] = 99
print("Original:", origional)
print("Reference:", ref)
print("Copy:", copy)
print("List Copy:", list_copy)
print("Sliced Copy:", sliced_copy)