from kivy.event import EventDispatcher
from kivy.properties import ObjectProperty, NumericProperty, BooleanProperty, ListProperty, StringProperty
from app.services.persistence_service import PersistenceService
from app.services.api_client import ApiClient

class LessonRunnerViewModel(EventDispatcher):
    current_step = ObjectProperty(None)
    index = NumericProperty(0)
    progress = NumericProperty(0.0)
    can_move_next = BooleanProperty(False)
    steps = ListProperty([])
    is_loading = BooleanProperty(False)
    error_message = StringProperty("")

    def __init__(self, module, api_client=None, **kwargs):
        super().__init__(**kwargs)
        self.module = module
        self.api_client = api_client or ApiClient()
        self._load_steps()

    def _load_steps(self):
        self.is_loading = True
        self.error_message = ""
        
        steps = self.api_client.fetch_steps(self.module.id)
        
        if steps is None:
            self.error_message = "Failed to load steps. Check your connection."
            self.steps = []
            self.is_loading = False
            return
        
        self.steps = steps
        
        # Fetch progress to resume at correct index
        progress_data = self.api_client.fetch_module_progress(self.module.id)
        if progress_data and "completed_step_ids" in progress_data:
            completed_ids = set(progress_data["completed_step_ids"])
            # Find the first uncompleted step
            resume_index = 0
            for i, step in enumerate(self.steps):
                if step.id not in completed_ids:
                    resume_index = i
                    break
            else:
                # All completed – start at last step
                resume_index = len(self.steps) - 1
            self.index = resume_index
        else:
            # Fallback to local persistence
            self.index = PersistenceService.get_last_step(self.module.id)
        
        if self.steps:
            self.current_step = self.steps[min(self.index, len(self.steps) - 1)]
        
        self._update_state()
        self.is_loading = False

    def next_step(self):
        if self.index < len(self.steps) - 1:
            self.index += 1
            self.current_step = self.steps[self.index]
            self._update_state()
            PersistenceService.save_progress(self.module.id, self.index)

    def _update_state(self):
        # Calculation should be 0.0 to 1.0
        self.progress = float(self.index) / len(self.steps) if self.steps else 0.0
        # Non-interactive steps (text) allow immediate 'Next'
        self.can_move_next = self.current_step and self.current_step.type == "text"

    def validate_answer(self, user_input):
        if self.current_step is None:
            return False
        
        if self.current_step.is_correct(user_input):
            # Submit step to server
            result = self.api_client.submit_step(self.current_step.id, user_input)
            if result is not None:
                self.can_move_next = True
                PersistenceService.save_progress(self.module.id, self.index)
                return True
        return False

    @property
    def is_last_step(self):
        return self.index >= len(self.steps) - 1

