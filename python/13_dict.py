prices={"りんご":150, "バナナ":100, "みかん":80}

name=input("果物の名前を入力してください：")

try:
    print(f"{name}は{prices[name]}円です。")
except KeyError:
    print(f"{name}はありません。")


    


