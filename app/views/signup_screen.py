from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import (
    MDTextField,
    MDTextFieldLeadingIcon,
    MDTextFieldTrailingIcon,
    MDTextFieldHelperText,
    MDTextFieldHintText,
)
from kivymd.uix.button import MDButton, MDButtonText, MDButtonIcon
from kivymd.uix.label import MDLabel
from kivymd.uix.progressindicator import MDCircularProgressIndicator
from kivymd.uix.divider import MDDivider
from kivy.uix.scrollview import ScrollView
from kivymd.app import MDApp


class SignupScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.view_model = None

        # Main container
        layout = MDBoxLayout(
            orientation="vertical",
            spacing="8dp",
            padding="8dp",
            adaptive_height=True,
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        )

        # Header
        layout.add_widget(
            MDLabel(
                text="Create Account",
                role="large",
                halign="center",
                theme_text_color="Primary",
            )
        )

        layout.add_widget(
            MDLabel(
                text="Sign up to get started",
                role="small",
                halign="center",
                theme_text_color="Secondary",
                adaptive_height=True,
            )
        )

        # Email Field with Validation UI
        self.email_field = MDTextField(
            mode="outlined",
            on_text_validate=self.handle_signup,
        )
        self.email_field.add_widget(MDTextFieldLeadingIcon(icon="email"))
        self.email_field.add_widget(MDTextFieldHintText(text="Email address"))
        self.email_helper = MDTextFieldHelperText(
            text="Enter a valid email",
            mode="on_error",
        )
        self.email_field.add_widget(self.email_helper)
        layout.add_widget(self.email_field)

        # Password Field with Visibility Toggle
        self.password_field = MDTextField(
            mode="outlined",
            password=True,
            on_text_validate=self.handle_signup,
        )
        self.password_field.add_widget(MDTextFieldLeadingIcon(icon="lock"))
        self.password_field.add_widget(MDTextFieldHintText(text="Password"))
        self.password_eye_icon = MDTextFieldTrailingIcon(icon="eye-off")
        self.password_eye_icon.bind(on_release=self.toggle_password_visibility)
        self.password_field.add_widget(self.password_eye_icon)
        layout.add_widget(self.password_field)

        # Confirm Password Field with Visibility Toggle
        self.confirm_password_field = MDTextField(
            mode="outlined",
            password=True,
            on_text_validate=self.handle_signup,
        )
        self.confirm_password_field.add_widget(MDTextFieldLeadingIcon(icon="lock-check"))
        self.confirm_password_field.add_widget(MDTextFieldHintText(text="Confirm Password"))
        self.confirm_eye_icon = MDTextFieldTrailingIcon(icon="eye-off")
        self.confirm_eye_icon.bind(on_release=self.toggle_confirm_password_visibility)
        self.confirm_password_field.add_widget(self.confirm_eye_icon)
        layout.add_widget(self.confirm_password_field)

        # Error Message Label
        self.error_label = MDLabel(
            text="",
            theme_text_color="Error",
            role="small",
            halign="center",
            adaptive_height=True,
        )
        layout.add_widget(self.error_label)

        # Sign Up Button & Loading Indicator
        self.button_container = MDBoxLayout(
            adaptive_size=True,
            pos_hint={"center_x": 0.5},
        )

        self.signup_btn = MDButton(radius="4dp")
        self.signup_btn.theme_width='Custom'
        
        btn_txt = MDButtonText(text="Sign Up", halign="center", valign="center")
        self.signup_btn.add_widget(btn_txt)
        self.signup_btn.style="outlined"
        self.signup_btn.bind(on_release=self.handle_signup)

        self.loader = MDCircularProgressIndicator(
            size_hint=(None, None),
            size=("24dp", "24dp"),
            active=False,
        )

        self.button_container.add_widget(self.signup_btn)
        layout.add_widget(self.button_container)

        # Divider
        layout.add_widget(MDDivider())

        # Navigation to Login
        self.nav_container = MDBoxLayout(
            orientation="vertical",
            adaptive_size=True,
            pos_hint={"center_x": 0.5},
            spacing="8dp",
        )

        self.nav_container.add_widget(
            MDLabel(
                text="Already have an account?",
                theme_text_color="Secondary",
                role="small",
                adaptive_height=True,
            )
        )

        self.login_btn = MDButton(style="text")
        self.login_btn.theme_width='Custom'
        self.login_btn.add_widget(MDButtonText(text="Sign In"))
        self.login_btn.bind(on_release=self.go_to_login)
        self.nav_container.add_widget(self.login_btn)

        layout.add_widget(self.nav_container)
        scroll = ScrollView()
        scroll.add_widget(layout)
        self.add_widget(scroll)

    def toggle_password_visibility(self, *args):
        """Switches password masking and updates the eye icon."""
        self.password_field.password = not self.password_field.password
        self.password_eye_icon.icon = "eye" if not self.password_field.password else "eye-off"

    def toggle_confirm_password_visibility(self, *args):
        """Switches confirm password masking and updates the eye icon."""
        self.confirm_password_field.password = not self.confirm_password_field.password
        self.confirm_eye_icon.icon = "eye" if not self.confirm_password_field.password else "eye-off"

    def handle_signup(self, *args):
        if not self.view_model:
            return

        # Sync data to ViewModel
        self.view_model.email = self.email_field.text
        self.view_model.password = self.password_field.text
        self.view_model.confirm_password = self.confirm_password_field.text

        # Reset UI errors
        self.email_field.error = False
        self.password_field.error = False
        self.confirm_password_field.error = False
        self.error_label.text = ""

        # Trigger signup logic
        self.view_model.attempt_signup(
            success_callback=lambda: MDApp.get_running_app().change_screen("dashboard")
        )

    def go_to_login(self, *args):
        """Navigate back to the login screen."""
        MDApp.get_running_app().change_screen("login")

    def set_view_model(self, vm):
        self.view_model = vm
        self.view_model.bind(
            is_loading=self.update_loading_ui,
            error_message=self.update_error_ui,
        )

    def update_loading_ui(self, instance, value):
        """Displays spinner and disables button during API call."""
        self.signup_btn.disabled = value
        if value:
            self.button_container.add_widget(self.loader)
            self.loader.active = True
        else:
            self.button_container.remove_widget(self.loader)
            self.loader.active = False

    def update_error_ui(self, instance, value):
        """Updates error labels and text field states."""
        self.error_label.text = value
        lower_error = value.lower()
        if "email" in lower_error:
            self.email_field.error = True
        if "password" in lower_error:
            self.password_field.error = True
            self.confirm_password_field.error = True

