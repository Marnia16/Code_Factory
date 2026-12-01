from backend.orchestrator.workflow import run_workflow

if __name__ == "__main__":
    idea = """
    Build a simple To-Do List application.

    Features:
    - Add a task
    - View all tasks
    - Mark tasks as completed
    - Delete tasks
    - Store tasks in a database

    Use Node.js and Express for the backend.
    Use HTML, CSS, and JavaScript for the frontend.
    Use SQLite for storage.
    """

    run_workflow(idea)