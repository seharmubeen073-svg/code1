#task11
#days of the week
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
#print the length and the type
print(len(days), type(days))
#print frst and last day
print(days[0], days[-1])
#print Tuesday to Friday with a slice
print(days[1:5])
#print three days with negative slice
print(days[-2])
print(days[:3])
print("Sat" in days, "Holiday" in days)