


def show_todo():

    i=0

    try:
        with open("todo.txt", "r", encoding="utf-8") as f:
            for line in f:
                i+=1
                print(f"{i}. "+line.strip())
    except:
        print("やることはありません。")


def add_todo():
      with open("todo.txt", "a", encoding="utf-8") as f:
          f.write(input("やることを入力してください：")+"\n")
          print("追加しました。")



while True:
    try:
        choice=int(input("1：見る、2：追加、3：終わる\n番号を入力してください："))

        if choice==1:
            show_todo()
        elif choice==2:
            add_todo()
        elif choice==3:
            print("終わります。")
            break
        else:
            print("1〜3の番号を入力してください。")    
            
    except ValueError:
        print("1〜3の番号を入力してください。")


            