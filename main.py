import sqlite3

con = sqlite3.connect("todo.db")
stuff = con.cursor()

stuff.execute("""
    CREATE TABLE IF NOT EXISTS Tasks (
        id INTEGER PRIMARY KEY,
        Task_description TEXT,
        Status BOOLEAN DEFAULT 0
    )
""")
con.commit()


def show_menu():
    print("""
===== TO-DO LIST MENU =====
1. Add Task
2. View Tasks
3. Mark Task as Complete
4. Delete Task
5. Exit
""")


def add_task():
    task_description = input("Enter the task description: ")
    stuff.execute(
        "INSERT INTO Tasks (Task_description, Status) VALUES (?, ?)",
        (task_description, False),
    )
    con.commit()
    print("Task added!")


def view_tasks():
    print("\nYour pending tasks:")
    stuff.execute("SELECT * FROM Tasks WHERE Status = 0")
    rows = stuff.fetchall()
    if not rows:
        print("No tasks found!")
    for row in rows:
        print(f"[{row[0]}] {row[1]}")


def mark_done():
    view_tasks()
    ids = input("\nEnter task ID(s) to mark done (e.g. 1 2 3): ")
    id_list = ids.strip().split()
    for task_id in id_list:
        stuff.execute("UPDATE Tasks SET Status = ? WHERE id = ?", (True, int(task_id)))
    con.commit()
    print(f"{len(id_list)} task(s) marked complete!")


def delete_task():
    view_tasks()
    ids = input("\nEnter task ID(s) to delete (e.g. 1 2 3): ")
    id_list = ids.strip().split()
    for task_id in id_list:
        stuff.execute("DELETE FROM Tasks WHERE id = ?", (int(task_id),))
    con.commit()
    print(f"{len(id_list)} task(s) deleted!")


while True:
    show_menu()
    choice = int(input("Enter choice: "))
    if choice == 1:
        add_task()
    elif choice == 2:
        view_tasks()
    elif choice == 3:
        mark_done()
    elif choice == 4:
        delete_task()
    elif choice == 5:
        con.close()
        print("Bye!")
        break
