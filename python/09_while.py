s=0

while 1:
    n=int(input("数字を入力してください（0で終わり）："))
    s+=n
    if n==0:
        break

print(f"合計は{s}です。")