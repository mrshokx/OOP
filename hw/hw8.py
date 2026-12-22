class TaskManager:
    def __init__(self):
        self.tasks = []       
        self.next_id = 1       

    def add_task(self, title):
        self.tasks.append((self.next_id, title, False))
        self.next_id += 1

    def complete_task(self, task_id):
        for i, (id, title, done) in enumerate(self.tasks):
            if id == task_id:
                self.tasks[i] = (id, title, True)
                return
        print("Bunday vazifa topilmadi")

    def delete_task(self, task_id):
        for task in self.tasks:
            if task[0] == task_id:
                self.tasks.remove(task)
                return
        print("Bunday vazifa topilmadi")

    def list_tasks(self):
        for id, title, done in self.tasks:
            holat = "Bajarildi" if done else "Bajarilmagan"
            print(f"{id}. {title} - {holat}")


manager = TaskManager()

manager.add_task("Python loyihasini tugatish")
manager.add_task("MySQL bilan ishlashni o'rganish")

manager.complete_task(1)
manager.delete_task(2)

manager.list_tasks()