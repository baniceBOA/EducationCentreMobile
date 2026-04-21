from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.slider import MDSlider
from kivymd.uix.button import MDButton, MDButtonText

def get_step_widget(step, vm):
    """Factory function to return the correct UI component."""
    if step.type == "text":
        return StepText(text=step.content)
    elif step.type == "quiz":
        return StepQuiz(step=step, vm=vm)
    elif step.type == "slider":
        return StepSlider(step=step, vm=vm)
    return MDLabel(text=f"Unknown step type: {step.type}", halign="center")

class StepText(MDLabel):
    def __init__(self, text, **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.role = "body-large"
        self.adaptive_height = True
        # Enable markup for the Markdown Parser we'll implement later
        self.markup = True 

class StepQuiz(MDBoxLayout):
    def __init__(self, step, vm, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = "12dp"
        self.adaptive_height = True
        
        self.add_widget(MDLabel(text=step.question, role="title-medium"))
        
        self.input = MDTextField(mode="outlined")
        self.input.add_widget(MDLabel(text="Enter your answer"))
        # Bind text change to VM validation logic
        self.input.bind(text=lambda instance, val: vm.validate_answer(val))
        self.add_widget(self.input)

class StepSlider(MDBoxLayout):
    def __init__(self, step, vm, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = "12dp"
        self.adaptive_height = True
        
        self.add_widget(MDLabel(text=step.content, role="title-medium"))
        
        self.slider = MDSlider(
            min=0, 
            max=100, 
            value=50,
            step=1
        )
        # Bind slider movement to VM validation
        self.slider.bind(value=lambda instance, val: vm.validate_answer(val))
        self.add_widget(self.slider)