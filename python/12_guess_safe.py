import random

target=random.randint(1, 10)
n=0

while True:

    try:
        aim=int(input("1から10の数を当ててください："))
    except ValueError:
        print("数字を入力してください。")
        continue
    
    n+=1
    
    if aim>target:
        print("もっと小さいです。")
    elif aim<target:
        print("もっと大きいです。")
    else:
        break

print(f"正解！{n}回で当たりました。")