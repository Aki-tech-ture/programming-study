memos=[]

while True:
    entry=str(input("買うものを入力してください（Enterだけで終わり）："))
    memos.append(entry)
    if entry=="":
        break


for i in range(len(memos)-1):
    print(f"{i+1}番目：{memos[i]}")


print(f"全部で{len(memos)-1}個です。")
