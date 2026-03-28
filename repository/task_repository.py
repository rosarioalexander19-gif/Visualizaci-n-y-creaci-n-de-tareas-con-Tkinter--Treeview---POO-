from model.task import Task


class TaskRepository:

    def __init__(self):
        self.tasks = []
        self.counter = 1

    def get_all(self):
        return self.tasks

    def create(self, title, description):

        task = Task(
            self.counter,
            title,
            description
        )

        self.tasks.append(task)
        self.counter += 1

        return task
