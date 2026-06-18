---

## 📄 main.py
```python
import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    status TEXT NOT NULL
)
""")

conn.commit()


def add_task(name):
    cursor.execute("INSERT INTO tasks (name, status) VALUES (?, ?)", (name, "pendente"))
    conn.commit()
    print("Tarefa adicionada!")


def list_tasks():
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    print("\n📌 Tarefas:")
    for task in tasks:
        print(f"{task[0]} - {task[1]} [{task[2]}]")


def complete_task(task_id):
    cursor.execute("UPDATE tasks SET status = 'concluída' WHERE id = ?", (task_id,))
    conn.commit()
    print("Tarefa concluída!")


def delete_task(task_id):
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    print("Tarefa removida!")


if __name__ == "__main__":
    while True:
        print("\n===== TASK MANAGER =====")
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Concluir tarefa")
        print("4 - Deletar tarefa")
        print("0 - Sair")

        choice = input("Escolha: ")

        if choice == "1":
            name = input("Nome da tarefa: ")
            add_task(name)

        elif choice == "2":
            list_tasks()

        elif choice == "3":
            task_id = input("ID da tarefa: ")
            complete_task(task_id)

        elif choice == "4":
            task_id = input("ID da tarefa: ")
            delete_task(task_id)

        elif choice == "0":
            break

conn.close()