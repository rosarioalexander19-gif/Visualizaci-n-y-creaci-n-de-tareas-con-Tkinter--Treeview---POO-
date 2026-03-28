class TaskService:

    def __init__(self, repository):
        self.repository = repository

    def get_all_tasks(self):
        return self.repository.get_all()

    def create_task(self, title, description):
        return self.repository.create(title, description)
