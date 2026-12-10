import random

target=random.randint(1, 10)
n=0

while True:
    aim=int(input("1から10の数を当ててください："))
    if aim>target:
        n+=1
        print("もっと小さいです。")
    elif aim<target:
        n+=1
        print("もっと大きいです。")
    else:
        n+=1
        break

print(f"正解！{n}回で当たりました。")