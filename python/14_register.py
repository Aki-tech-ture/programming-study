prices={"りんご":150, "バナナ":100, "みかん":80}
total=0

while True:

    name=input("果物の名前を入力してください（Enterだけで会計）：")

    if name in prices:
        print(f"{name}は{prices[name]}円です。")
        total+=prices[name]
    elif name=="":
        break
    else:
        print(f"{name}はありません。")

print(f"合計は{total}円です。")



    


