prices={"りんご":150, "バナナ":100, "みかん":80}
total=0
bought=[]

while True:

    name=input("果物の名前を入力してください（Enterだけで会計）：")

    if name in prices:
        print(f"{name}は{prices[name]}円です。")
        total+=prices[name]
        bought.append(name)
    elif name=="":
        break
    else:
        print(f"{name}はありません。")

print(f"合計は{total}円です。")

with open("receipt.txt", "w", encoding="utf-8") as f:
    for i in range(len(bought)):
        f.write(bought[i]+" "+str(prices[bought[i]])+"円\n")
    f.write("合計"+" "+str(total)+"円\n")

    print("receipt.txt"+" "+"に保存しました。")
    