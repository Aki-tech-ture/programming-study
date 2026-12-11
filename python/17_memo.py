try:
    with open("memo.txt", "r", encoding="utf-8") as f:
        print("これまでのメモです。")
        for line in f:
            print(line.strip())
    
except FileNotFoundError:
    print("メモはまだありません。")

with open("memo.txt", "a", encoding="utf-8") as f:
        f.write(input("新しいメモを入力してください：")+"\n")    
        print("memo.txt に書き足しました。")