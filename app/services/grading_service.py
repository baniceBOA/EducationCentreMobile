

class GradingService:
    @staticmethod
    def check_answer(step, user_input):
        if user_input is None:
            return False

        if step.type == "quiz":
            return str(user_input).strip().lower() == str(step.correct_answer).strip().lower()

        if step.type == "slider":
            try:
                value = float(user_input)
            except (ValueError, TypeError):
                return False
            return abs(value - step.target_value) <= step.threshold

        return False

    @staticmethod
    def validate_slider(step, user_value):
        """Matches web GradeService.validate logic with float safety."""
        try:
            val = float(user_value)
            target = float(step.target_value)
            threshold = float(step.threshold)
            
            return abs(val - target) <= threshold
        except (ValueError, TypeError):
            # Prevents crashes if data is malformed
            return False


    