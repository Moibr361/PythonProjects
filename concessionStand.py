menu={"juice":12,
      "tea":5,
      "popcorn":13,
      "hotdog":18,
      "candy":4,
      "soda":17,
      "water":6,
      "pizza":20,
      "lemonade":14}
cart=[]
total=0

print("____________________ menu:___________________")
for key,value in menu.items():
    print(f"{key:<10}: ${value:.2f}")
print("____________________________________________")

while True :
    food=input("enter a food rom the menu or(q to quit):").lower()
    if food =="q":
        break
    elif menu.get(food) is not None :
        cart.append(food)
print("_______________Your Order:__________________")

print(cart)

for food in cart:
        total+=menu.get(food)
print(f"the total is: ${total:.2f}")