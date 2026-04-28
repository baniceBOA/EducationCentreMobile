from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import (
    MDTextField,
    MDTextFieldLeadingIcon,
    MDTextFieldTrailingIcon,
    MDTextFieldHelperText,
    MDTextFieldHintText
)
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDLabel
from kivymd.uix.progressindicator import MDCircularProgressIndicator
from kivymd.app import MDApp

from app.views.components.touchabletrailingicon import TouchableTrailingIcon


class LoginScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.view_model = None

        # Main container
        layout = MDBoxLayout(
            orientation="vertical",
            spacing="20dp",
            padding="32dp",
            adaptive_height=True,
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        )

        # Header
        layout.add_widget(
            MDLabel(
                text="Education Centre",
                role="large",
                halign="center",
                theme_text_color="Primary",
            )
        )

        # Email Field with Validation UI
        self.email_field = MDTextField(
            mode="outlined",
            on_text_validate=self.handle_login
        )
        self.email_field.add_widget(MDTextFieldLeadingIcon(icon="email"))
        self.email_field.add_widget(MDTextFieldHintText(text="Email address"))
        self.email_helper = MDTextFieldHelperText(
            text="Enter a valid email", 
            mode="on_error"
        )
        self.email_field.add_widget(self.email_helper)
        layout.add_widget(self.email_field)

        # Password Field with Visibility Toggle
        self.password_field = MDTextField(
            mode="outlined", 
            password=True,
            on_text_validate=self.handle_login
        )
        self.password_field.add_widget(MDTextFieldLeadingIcon(icon="lock"))
        self.password_field.add_widget(MDTextFieldHintText(text="Password"))
        
        # Trailing icon for password visibility
        self.eye_icon = TouchableTrailingIcon(icon="eye-off")
        self.eye_icon.bind(on_release=self.toggle_password_visibility)
        self.password_field.add_widget(self.eye_icon)
        layout.add_widget(self.password_field)

        # Error Message Label
        self.error_label = MDLabel(
            text="",
            theme_text_color="Error",
            role="small",
            halign="center",
            adaptive_height=True
        )
        layout.add_widget(self.error_label)

        # Login Button & Loading Indicator
        self.button_container = MDBoxLayout(adaptive_size=True, pos_hint={"center_x": 0.5})

        self.login_btn = MDButton(style="filled")
        self.login_btn.theme_width = 'Custom'
        self.login_btn.add_widget(MDButtonText(text="Sign In"))
        self.login_btn.bind(on_release=self.handle_login)

        self.loader = MDCircularProgressIndicator(
            size_hint=(None, None),
            size=("24dp", "24dp"),
            active=False
        )

        self.button_container.add_widget(self.login_btn)
        layout.add_widget(self.button_container)

        # Navigation to Signup
        from kivymd.uix.divider import MDDivider

        layout.add_widget(MDDivider())

        self.nav_container = MDBoxLayout(
            orientation='vertical',
            adaptive_size=True,
            pos_hint={"center_x": 0.5},
            spacing="8dp",
        )

        self.nav_container.add_widget(
            MDLabel(
                text="Don't have an account?",
                theme_text_color="Secondary",
                role="small",
                adaptive_height=True,
            )
        )

        self.signup_nav_btn = MDButton(style="text")
        self.signup_nav_btn.theme_width = 'Custom'
        self.signup_nav_btn.add_widget(MDButtonText(text="Sign Up"))
        self.signup_nav_btn.bind(on_release=self.go_to_signup)
        self.nav_container.add_widget(self.signup_nav_btn)

        layout.add_widget(self.nav_container)

        self.add_widget(layout)

    def go_to_signup(self, *args):
        """Navigate to the signup screen."""
        MDApp.get_running_app().change_screen("signup")

    def toggle_password_visibility(self, *args):
        """Switches password masking and updates the eye icon."""
        print("Toggling password visibility")
        self.password_field.password = not self.password_field.password
        self.eye_icon.icon = "eye" if not self.password_field.password else "eye-off"

    def handle_login(self, *args):
        if not self.view_model:
            return

        # Sync data to ViewModel 
        self.view_model.email = self.email_field.text
        self.view_model.password = self.password_field.text
        
        # Reset UI errors
        self.email_field.error = False
        self.error_label.text = ""

        # Trigger login logic 
        self.view_model.attempt_login(
            success_callback=lambda: MDApp.get_running_app().change_screen("dashboard")
        )

    
    def set_view_model(self, vm):
        self.view_model = vm
        self.view_model.bind(
            is_loading=self.update_loading_ui,
            error_message=self.update_error_ui,
        )


    def update_loading_ui(self, instance, value):
        """Displays spinner and disables button during API call[cite: 102]."""
        self.login_btn.disabled = value
        if value:
            self.button_container.add_widget(self.loader)
            self.loader.active = True
        else:
            self.button_container.remove_widget(self.loader)
            self.loader.active = False

    def update_error_ui(self, instance, value):
        """Updates error labels and text field states."""
        self.error_label.text = value
        if "email" in value.lower():
            self.email_field.error = True