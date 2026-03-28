import tkinter as tk
from tkinter import ttk


class AppWindow(tk.Tk):

    def __init__(self, task_service):
        super().__init__()

        self.task_service = task_service

        self.title("Sistema de Tareas")
        self.geometry("700x450")

        self.create_widgets()
        self.load_tasks()

    def create_widgets(self):

        titulo = tk.Label(
            self,
            text="Sistema de Tareas",
            font=("Arial", 14)
        )
        titulo.pack(pady=10)

        form_frame = tk.Frame(self)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Titulo:").grid(row=0, column=0)
        self.title_entry = tk.Entry(form_frame)
        self.title_entry.grid(row=0, column=1)

        tk.Label(form_frame, text="Descripcion:").grid(row=1, column=0)
        self.description_entry = tk.Entry(form_frame)
        self.description_entry.grid(row=1, column=1)

        boton = tk.Button(
            self,
            text="Crear Tarea",
            command=self.create_task
        )
        boton.pack(pady=10)

        self.tree = ttk.Treeview(
            self,
            columns=("id", "title", "description"),
            show="headings"
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("title", text="Titulo")
        self.tree.heading("description", text="Descripcion")

        self.tree.pack(expand=True, fill="both")

    def load_tasks(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        tasks = self.task_service.get_all_tasks()

        for task in tasks:
            self.tree.insert(
                "",
                "end",
                values=(
                    task.id,
                    task.title,
                    task.description
                )
            )

    def create_task(self):

        title = self.title_entry.get()
        description = self.description_entry.get()

        if title == "":
            return

        self.task_service.create_task(
            title,
            description
        )

        self.title_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)

        self.load_tasks()
