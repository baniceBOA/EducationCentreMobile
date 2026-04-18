from app.models.step import Step

class Module:
    def __init__(self, module_id, title, steps=None):
        self.id = module_id
        self.title = title
        self.steps = steps or []

    @classmethod
    def from_json(cls, data):
        steps_data = data.get("steps", [])
        steps_objs = [Step.from_json(s) for s in steps_data]
        return cls(
            module_id=data.get("id"),
            title=data.get("title"),
            steps=steps_objs
        )