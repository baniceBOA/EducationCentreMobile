

class GradingService:
    @staticmethod
    def check_answer(step, user_input):
        """Matches web GradeService.check_answer logic."""
        if user_input is None:
            return False
            
        cleaned_input = str(user_input).strip().lower()
        target = str(step.correct_answer).strip().lower()
        
        return cleaned_input == target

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