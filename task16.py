# Task 16
# Karyana Store

stock = ["rice", "sugar", "flour"]
rates = [180, 160, 120]

stock.append("oil")
rates += (550,)

# Print both and check whether their lengths are equal
print(stock)
print(rates)
print(len(stock) == len(rates))

rates_list = list(rates)
rates_list.sort()

print(rates_list[-1], rates_list[0])

sorted_stock = stock.copy()
sorted_stock.sort()

print(sorted_stock, stock)




