class TaskNotFoundError(Exception):
    """Raised when a task with the given ID is not found in the database."""

    def __init__(self, task_id: str):
        self.task_id = task_id
        super().__init__(f"Task with ID '{task_id}' not found.")


class InvalidTaskStateError(Exception):
    """Raised when a task is in an unexpected state for a given operation."""

    def __init__(self, task_id: str, current_state: str, expected_state: str):
        self.task_id = task_id
        self.current_state = current_state
        self.expected_state = expected_state
        super().__init__(
            f"Cannot update task '{task_id}'. "
            f"Current state is '{current_state}', but expected '{expected_state}'."
        )
