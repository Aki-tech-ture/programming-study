def tax(price):
    return int(price+(1/10)*price)

price=100
print(f"{price}円の商品は税込{tax(price)}円です。")

price=250
print(f"{price}円の商品は税込{tax(price)}円です。")
