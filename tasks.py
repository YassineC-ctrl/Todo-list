def add_task():
    task = input("Enter a task: ")


    file = open("todo.txt", "a")
    file.write(task + '\n')

    file.close()

def delete_task():
    delete = input("What you want to delete: ")
    
    file = open("todo.txt", "r")
    content = file.read()
    lines = content.splitlines()

    new_lines = []
    for line in lines:
        if line != delete:
            new_lines.append(line)

    file = open("todo.txt", "w")
    for line in new_lines:
        file.write(line + '\n')

    file.close()

def mark_done():
    line_tomark = input("what line you want to mark: ")
    
    file = open("todo.txt", "r")
    lines = file.read().splitlines()    
    new_line = []

    for line in lines:
        if line == line_tomark:
            new_line.append(line + " .done")
        else:
            new_line.append(line)


    file = open("todo.txt", "w")
    for line in new_line:
        file.write(line + '\n')
    
    file.close()

def show_task():
    file = open("todo.txt", "r")
    content = file.read()
    lines = content.splitlines()
    number = 0

    for line in lines:
        number += 1
        print(f"{number}. {line}")
    file.close()
    

choice = input("Enter a choice(add/show/delete/mark): ")

if choice == 'add':
    add_task()
elif choice == 'show':
    show_task()
elif choice == 'delete':
    delete_task()
elif choice == 'mark':
    mark_done()

else:
    print("Invalid choice")