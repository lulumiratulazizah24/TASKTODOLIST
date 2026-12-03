
class BaseTask:
    """Class induk untuk data tugas."""

    def __init__(self, title, description=""):
        self.title = title
        self.description = description


class Task(BaseTask):
    """Class Task mewarisi BaseTask."""

    def __init__(
        self,
        title,
        description="",
        task_id=None,
        is_completed=False,
        created_at=None
    ):
        super().__init__(title, description)

        self.id = task_id
        self.is_completed = bool(is_completed)
        self.created_at = created_at

    def to_dict(self):
        """Mengubah objek Task menjadi dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "is_completed": self.is_completed,
            "created_at": self.created_at
        }
