def task():
    print("|----- WELCOME TO ( TO DO LIST ) Made By UMANG GHOGHARI-----| ")

    task_list = []
    task = int(input("Enter Tasks > "))

    for i in range(1, task + 1):
        task_name = input(f"Enter Task > {i} ")
        task_list.append(task_name)

    print(f"Todays Tasks Are {task_list}\n")

    while 1:
        print("Operation List ")
        operations = int(input("1- ADD\n 2- UPDATE\n 3-REMOVE\n 4-VIEW\n 5-EXIT\n"))

        if operations == 1:
            add = input("Enter Your New Task > ")
            task_list.append(add)
            print("Your Task Has Been Sucessfully added")

        elif operations == 2:
            older = input("Enter The task Name You Want To Update")

            if older in task_list:

                index = task_list.index(older)
                new_task = input("Enter The New task")
                task_list[index] = new_task
                print("Task Updated Successfully!")
            else:
                print("Task Not Found ")
                
        elif operations == 3:
            remove = input("Enter Task You Want To Remove : ")
            
            if remove in task_list:
                
                rem_index = task_list.index(remove)
                del task_list[rem_index]
                print("Item Deleted Successfully")

        elif operations == 4:
            print(task_list)

        elif operations == 5:
            print("You Are Exited Successfully")
            break

        else:
            print("Command Not Found")
task()
