def add_record():

    try:
        with open("kakeibo.txt", "a", encoding="utf-8") as f:
            f.write(input("品名を入力してください：")+","+f"{int(input("金額を入力してください："))}"+"\n")
            print("記録しました。")

    except ValueError:
        print("金額は数字で入力してください。")

def show_records():

    kakeibo=[]
    total=0

    try:
        with open("kakeibo.txt", "r", encoding="utf-8") as f:

            for line in f:
                kakeibo.append(line.strip().split(","))

            for set in kakeibo:
                print(set[0]+" "+set[1]+"円")
                total+=int(set[1])

        print("合計"+" "+f"{total}"+"円")

    except FileNotFoundError:
        print("まだ記録がありません。")

    kakeibo=[]

def show_by_item():
    
    kakeibo_dict={}
    total=0

    try:
        with open("kakeibo.txt", "r", encoding="utf-8") as f:

            for line in f:
                item=line.strip().split(",")
                if item[0] in kakeibo_dict:
                    kakeibo_dict[item[0]]+=int(item[1])
                else:
                    kakeibo_dict[item[0]]=int(item[1])

            for name in kakeibo_dict:
                print(f"{name}"+" "+f"{kakeibo_dict[name]}円")

    except FileNotFoundError:
        print("まだ記録がありません。")

    kakeibo_dict=[]

    
        
while True:

    try:
        choice=int(input("1：記録する、2：一覧と合計、3：品名ごとの合計、4：終わる\n番号を入力してください："))

        if choice==1:
            add_record()
        elif choice==2:
            show_records()
        elif choice==3:
            show_by_item()
        elif choice==4:
            print("終わります。")
            break
        else:
            print("1〜4の番号を入力してください。")

    except ValueError:
        print("1〜4の番号を入力してください。")