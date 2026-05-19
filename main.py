import sqlite3

DATABASE_NAME = "todo.db"


def init_db():
    """Initializes the database and creates the table if it doesn't exist."""
    # Using with so it automatically commit changes and closes it
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_description TEXT NOT NULL,
                status BOOLEAN DEFAULT 0
            )
        """)


# First Menu
def show_menu():
    print("""
===== TO-DO LIST MENU =====
1. Add Task
2. View Tasks
3. Mark Task as Complete
4. Delete Task
5. Exit
""")


# All functions of App


def add_task():
    task_description = input("Enter the task description: ").strip()
    if not task_description:
        print(" Task description cannot be empty!")
        return

    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Tasks (task_description, status) VALUES (?, ?)",
            (task_description, False),
        )
    print("Task added!")


def get_pending_tasks():
    """Helper to fetch and print tasks.

    Returns True if tasks exist, False otherwise.
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, task_description FROM Tasks WHERE status = 0")
        rows = cursor.fetchall()

    if not rows:
        print("\n No pending tasks found!")
        return False

    print("\nYour pending tasks:")
    for row in rows:
        print(f"[{row[0]}] {row[1]}")
    return True


def mark_done():
    # If there are no tasks, exit early
    if not get_pending_tasks():
        return

    ids_input = input("\nEnter task ID(s) to mark done (separated by spaces): ")
    id_list = ids_input.strip().split()

    if not id_list:
        print(" No IDs entered.")
        return

    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        success_count = 0
        for task_id in id_list:
            try:
                # Ensure the input is an integer before querying
                cursor.execute(
                    "UPDATE Tasks SET status = ? WHERE id = ?", (True, int(task_id))
                )
                if cursor.rowcount > 0:
                    success_count += 1
            except ValueError:
                print(f"'{task_id}' is not a valid ID. Skipping.")

    print(f"{success_count} task(s) marked complete!")


def delete_task():
    if not get_pending_tasks():
        return

    ids_input = input("\nEnter task ID(s) to delete (separated by spaces): ")
    id_list = ids_input.strip().split()

    if not id_list:
        print(" No IDs entered.")
        return

    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        success_count = 0
        for task_id in id_list:
            try:
                cursor.execute("DELETE FROM Tasks WHERE id = ?", (int(task_id),))
                if cursor.rowcount > 0:
                    success_count += 1
            except ValueError:
                print(f" '{task_id}' is not a valid ID. Skipping.")

    print(f"{success_count} task(s) deleted!")


# Main User Interaction


def main():
    init_db()

    while True:
        show_menu()
        try:
            choice = int(input("Enter choice (1-5): "))
        except ValueError:
            print(" Invalid input. Please enter a number between 1 and 5.")
            continue

        if choice == 1:
            add_task()
        elif choice == 2:
            get_pending_tasks()
        elif choice == 3:
            mark_done()
        elif choice == 4:
            delete_task()
        elif choice == 5:
            print("Goodbye!")
            break
        else:
            print(" Invalid choice. Please select from options 1 to 5.")


if __name__ == "__main__":
    main()
