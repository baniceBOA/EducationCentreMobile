from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.screen import MDScreen
from kivymd.uix.progressindicator import MDLinearProgressIndicator


class LessonScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.container = MDBoxLayout(orientation="vertical", spacing="12dp", padding="16dp", adaptive_height=True)
        scroll = MDScrollView()
        scroll.add_widget(self.container)
        self.progress_bar = MDLinearProgressIndicator(
            value=0, 
            type="determinate",
            pos_hint={"top": 1}
        )
        self.add_widget(self.progress_bar)
        self.add_widget(scroll)

    def render_step(self, step_model):
        """Clears current view and injects the new step component."""
        self.container.clear_widgets()
        component = self.get_component_for_step(step_model)
        self.container.add_widget(component)

    def get_component_for_step(self, step):
        if step.type == "text":
            return StepTextContent(text=step.content)
        elif step.type == "quiz":
            return StepQuizContent(question=step.question, step_id=step.id)
        return MDLabel(text="Unknown Step Type")

        

    def on_vm_update(self, instance, value):
        """Called when current_step changes in VM."""
        self.progress_bar.value = self.vm.progress * 100
        self.render_step(self.vm.current_step)

    def render_step(self, step):
        # Clears current sub-components (Quiz/Text/Slider)
        self.ids.step_container.clear_widgets()
        
        # Factory method to get the M3 component
        component = self.get_step_ui(step)
        self.ids.step_container.add_widget(component)



class LessonScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = MDBoxLayout(orientation="vertical")
        
        # 1. Initialize the M3 Progress Indicator
        self.progress_bar = MDLinearProgressIndicator(
            value=0,
            type="determinate",
            # Indigo is our primary palette from main.py
        )
        
        self.layout.add_widget(self.progress_bar)
        
        # 2. Container for the dynamic step content (Text/Quiz/Slider)
        self.step_container = MDBoxLayout(orientation="vertical", padding="16dp")
        self.layout.add_widget(self.step_container)
        
        self.add_widget(self.layout)

    def bind_vm(self, vm):
        self.vm = vm
        # Bind the ViewModel's progress to the UI component's value
        self.vm.bind(progress=self.update_progress_ui)

    def update_progress_ui(self, instance, value):
        # Update the progress bar value (0-100)
        self.progress_bar.value = value

# --- Sub-Components ---

class StepTextContent(MDLabel):
    def __init__(self, text, **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.role = "body-large"  # M3 Typography
        self.adaptive_height = True

class StepQuizContent(MDBoxLayout):
    def __init__(self, question, step_id, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = "20dp"
        self.adaptive_height = True
        
        self.add_widget(MDLabel(text=question, role="title-medium"))
        
        self.answer_field = MDTextField(mode="outlined")
        self.answer_field.add_widget(MDLabel(text="Your Answer"))
        self.add_widget(self.answer_field)
        
        btn = MDButton(style="filled")
        btn.add_widget(MDButtonText(text="Check Answer"))
        # In a real build, this would bind to the ViewModel's check_logic
        self.add_widget(btn)