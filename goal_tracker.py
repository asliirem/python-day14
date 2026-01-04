class SubTask:
    def __init__(self, name):
        self.name = name
        self.completed = False


class Goal:
    def __init__(self, title):
        self.title = title
        self.subtasks = []

    def add_subtask(self, name):
        subtask = SubTask(name)
        self.subtasks.append(subtask)

    def complete_subtask(self, index):
        if 0 <= index < len(self.subtasks):
            self.subtasks[index].completed = True

    def progress(self):
        if len(self.subtasks) == 0:
            return 0

        completed_count = 0
        for task in self.subtasks:
            if task.completed:
                completed_count += 1

        percentage = (completed_count / len(self.subtasks)) * 100
        return int(percentage)

    def display(self):
        print(f"Hedef: {self.title}")

        for i, task in enumerate(self.subtasks):
            status = "✔" if task.completed else "✘"
            print(f"{i + 1}. {task.name} {status}")

        print(f"İlerleme: %{self.progress()}")
        print("-" * 30)


goal = Goal("YKS Çalışma")

goal.add_subtask("Matematik deneme çöz")
goal.add_subtask("Türkçe paragraf")
goal.add_subtask("Fizik mekanik tekrarı")
goal.add_subtask("Biyoloji not çıkar")

goal.complete_subtask(0)
goal.complete_subtask(2)

goal.display()
