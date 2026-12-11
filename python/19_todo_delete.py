todos=[]



def show_todo():

    i=0

    try:
        with open("todo.txt", "r", encoding="utf-8") as f:
            for line in f:
                i+=1
                print(f"{i}. "+line.strip())
                
    except FileNotFoundError:
        print("やることはありません。")

def add_todo():
    with open("todo.txt", "a", encoding="utf-8") as f:
        entry=input("やることを入力してください：")
        f.write(entry+"\n")
        todos.append(entry+"\n")
        print("追加しました。")

def delete_todo():
    if todos:
        try:
            delete=int(input("消す番号を入力してください："))-1
            if delete in range(len(todos)):
                print(f"「{todos[delete].strip()}」を消しました。")
                todos.pop(delete)
                with open("todo.txt", "w", encoding="utf-8") as f:
                    for todo in todos:
                        f.write(f"{todo}")
            else:
                print("その番号はありません。")            
        except ValueError:
            print("その番号はありません。")
    else:
        print("やることはありません。")
            









try:
    with open("todo.txt", "r", encoding="utf-8") as f:
        for line in f:
            todos.append(line)
except FileNotFoundError:
    pass



while True:
    try:
        choice=int(input("1：見る、2：追加、3：消す、4：終わる\n番号を入力してください："))

        if choice==1:
            show_todo()
        elif choice==2:
            add_todo()
        elif choice==3:
            delete_todo()
        elif choice==4:
            print("終わります。")
            break
        else:
            print("1〜4の番号を入力してください。")    
        
    except ValueError:
        print("1〜4の番号を入力してください。")




todos=[]


            