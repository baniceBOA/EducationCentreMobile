from kivy.uix.behaviors import ButtonBehavior
from kivymd.uix.textfield import MDTextFieldTrailingIcon 
class TouchableTrailingIcon(MDTextFieldTrailingIcon,
                            ButtonBehavior):
    """Custom trailing icon that can be tapped to toggle password visibility."""
    pass