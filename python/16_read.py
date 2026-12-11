try:
    with open("receipt.txt", "r", encoding="utf-8") as f:
        print("レシートの中身です。")
        for line in f:
            print(line.strip())
except FileNotFoundError:
    print("レシートがありません。")

    