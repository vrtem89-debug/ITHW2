class Task:
    def __init__(self, title, description, deadline):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.completed = False

    def mark_completed(self):
        self.completed = True

    def show_task(self):
        status = "Completed" if self.completed else "Not completed"

        print(f"Title: {self.title}")
        print(f"Description: {self.description}")
        print(f"Deadline: {self.deadline}")
        print(f"Status: {status}")
        print("-" * 30)


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        print(f'Task "{task.title}" added.')

    def remove_task(self, title):
        for task in self.tasks:
            if task.title == title:
                self.tasks.remove(task)
                print(f'Task "{title}" removed.')
                return

        print(f'Task "{title}" not found.')

    def complete_task(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_completed()
                print(f'Task "{title}" marked as completed.')
                return

        print(f'Task "{title}" not found.')

    def show_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        print("Task List:")
        print("=" * 30)

        for task in self.tasks:
            task.show_task()
manager = TaskManager()

task1 = Task(
    "Do homework",
    "Complete math exercises",
    "2026-05-15"
)

task2 = Task(
    "Buy groceries",
    "Milk, bread, eggs",
    "2026-05-10"
)

manager.add_task(task1)
manager.add_task(task2)

print()

manager.show_tasks()

manager.complete_task("Do homework")

print()


manager.show_tasks()

manager.remove_task("Buy groceries")

print()

manager.show_tasks()