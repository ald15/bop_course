products = ["помидоры","огурцы","хлеб","молоко","мясо"]
stock = [1,0,3,0,5]
inventory = list(zip(products, stock))
available = []
print(inventory)

def in_stock(pair):
  return pair[1] > 0
for i in range(len(inventory)):
  pair = inventory[i]
  if in_stock(pair):
    available.append(pair)
print(available)
del available[:2]
print(available)