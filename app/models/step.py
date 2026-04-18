from app.services.grading_service import GradingService
class Step:
    def __init__(self, step_id, step_type, **kwargs):
        self.id = step_id
        self.type = step_type
        self.content = kwargs.get("content", "")
        self.question = kwargs.get("question", "")
        self.correct_answer = kwargs.get("correct_answer", "")
        self.target_value = kwargs.get("target_value", 0)
        self.threshold = kwargs.get("threshold", 0)

    @classmethod
    def from_json(cls, data):
        return cls(
            step_id=data.get("id"),
            step_type=data.get("type"),
            **data
        )

    def check_answer(self, user_input):
        """Data processing logic migrated from web service."""
        if self.type == "quiz":
            return str(user_input).strip() == str(self.correct_answer).strip()
        
        if self.type == "slider":
            try:
                val = float(user_input)
                return abs(val - self.target_value) <= self.threshold
            except (ValueError, TypeError):
                return False
        
        return True # Default for text/video steps
    def is_correct(self, user_input):
        if self.type == "quiz":
            return GradingService.check_answer(self, user_input)
        if self.type == "slider":
            return GradingService.validate_slider(self, user_input)
        return True # Default for non-interactive steps





    