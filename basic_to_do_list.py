# Ekdum simple To-Do List bina functions ke

todo_list = []

while True:
    print("\n==============================")
    print("      🚀 MY TO-DO LIST        ")
    print("==============================")
    print("1. ➕ Add a Task")
    print("2. 📋 View All Tasks")
    print("3. ❌ Delete a Task")
    print("4. 🚪 Exit")
    print("==============================")
    
    choice = input("Select an option (1-4): ")
    
    if choice == '1':
        task = input("\nEnter the task name: ")
        if task.strip():
            todo_list.append(task)
            print(f"✔️ Task '[{task}]' added!")
        else:
            print("⚠️ Task cannot be empty!")
            
    elif choice == '2':
        # Agar list khali hai
        if len(todo_list) == 0:
            print("\n📭 Database Empty! No tasks found.")
        # Agar list mein tasks hain
        else:
            print("\n📋 CURRENT PENDING TASKS:")
            number = 1
            for task in todo_list:
                print(f"  {number}. {task}")
                number = number + 1
                
    elif choice == '3':
        if len(todo_list) == 0:
            print("\n📭 Nothing to delete!")
        else:
            print("\n📋 Current Tasks:")
            number = 1
            for task in todo_list:
                print(f"  {number}. {task}")
                number = number + 1
                
            try:
                task_num = int(input("\nEnter task number to delete: "))
                if 1 <= task_num <= len(todo_list):
                    removed = todo_list.pop(task_num - 1)
                    print(f"🔥 Deleted: {removed}")
                else:
                    print("⚠️ Invalid number!")
            except ValueError:
                print("🚨 Please enter a number only!")
                
    elif choice == '4':
        print("\nGoodbye! 🏎️💨")
        break
        
    else:
        print("🚨 Invalid Option! Choose 1, 2, 3, or 4.")