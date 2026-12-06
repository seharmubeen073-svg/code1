#task13
#update a price tuple
prices = [250, 400, 150]
#price[0] = 300 this gives a TypeError because tuple cannot add value directly using index
price = list(prices)
prices = tuple(prices)
print(prices)
prices += (500,)
print(prices)
price = list(prices)
price.remove(400)
price = tuple(prices)
print(prices)
