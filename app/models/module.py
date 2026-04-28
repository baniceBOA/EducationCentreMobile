from app.models.step import Step


class Module:
    def __init__(self, module_id, title=None, steps=None):
        self.id = module_id
        self.title = title
        self.steps = steps or []

    @classmethod
    def from_json(cls, data: dict):
        steps = [Step.from_json(s) for s in data.get("steps", [])]
        return cls(
            module_id=data.get("id"),
            title=data.get("title"),
            steps=steps,
        )

