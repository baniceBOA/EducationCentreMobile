from kivy.event import EventDispatcher
from kivy.properties import ObjectProperty, NumericProperty, BooleanProperty
from app.services.persistence_service import PersistenceService

class LessonRunnerViewModel(EventDispatcher):
    current_step = ObjectProperty(None)
    index = NumericProperty(0)
    progress = NumericProperty(0.0)
    can_move_next = BooleanProperty(False)

    def __init__(self, module, **kwargs):
        super().__init__(**kwargs)
        self.module = module
        self.index = PersistenceService.get_last_step(module.id)
        self.current_step = self.module.steps[min(self.index, len(self.module.steps) - 1)]
        self._update_state()


    def next_step(self):
        if self.index < len(self.module.steps) - 1:
            self.index += 1
            self.current_step = self.module.steps[self.index]
            self._update_state()
            PersistenceService.save_progress(self.module.id, self.index)

    def _update_state(self):
        # Calculation should be 0.0 to 1.0 if the test expects floats
        self.progress = float(self.index) / len(self.module.steps) if self.module.steps else 0.0
        # Non-interactive steps (text) allow immediate 'Next'
        self.can_move_next = self.current_step.type == "text"

    def validate_answer(self, user_input):
        if self.current_step.is_correct(user_input):
            self.can_move_next = True
            return True
        return False

    @property
    def is_last_step(self):
        return self.index >= len(self.module.steps) - 1




