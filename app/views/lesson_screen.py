from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.progressindicator import MDLinearProgressIndicator
from kivymd.uix.appbar import (
    MDTopAppBar,
    MDTopAppBarLeadingButtonContainer,
    MDActionTopAppBarButton,
)
from kivymd.uix.label import MDLabel
from kivymd.app import MDApp

# Internal components for different step types
from app.views.components.step_factory import get_step_widget


class LessonScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.vm = None

        # Main Layout
        self.main_layout = MDBoxLayout(orientation="vertical")

        # 1. Top App Bar (M3 Style)
        self.app_bar = MDTopAppBar(type="small")
        # Add headline label manually since headline_text parameter
        # is not supported in this KivyMD version
        headline = MDLabel(
            text="Lesson",
            halign="left",
            valign="center",
            theme_text_color="Primary"
        )
        self.app_bar.add_widget(headline)
        leading_nav = MDTopAppBarLeadingButtonContainer()
        back_btn = MDActionTopAppBarButton(icon="arrow-left")
        back_btn.bind(on_release=lambda x: self.go_back())
        leading_nav.add_widget(back_btn)
        self.app_bar.add_widget(leading_nav)
        self.main_layout.add_widget(self.app_bar)

        # 2. Progress Indicator
        self.progress_bar = MDLinearProgressIndicator(
            value=0,
            type="determinate",
            size_hint_y=None,
            height="4dp",
        )
        self.main_layout.add_widget(self.progress_bar)

        # 3. Dynamic Content Area (Scrollable)
        self.scroll = MDScrollView()
        self.step_container = MDBoxLayout(
            orientation="vertical",
            spacing="16dp",
            padding="24dp",
            adaptive_height=True
        )
        self.scroll.add_widget(self.step_container)
        self.main_layout.add_widget(self.scroll)

        # 4. Bottom Navigation Action
        self.bottom_bar = MDBoxLayout(
            adaptive_height=True,
            padding="16dp",
            md_bg_color=self.theme_cls.surfaceColor
        )
        self.next_btn = MDButton(
            style="filled",
            pos_hint={"center_x": 0.5},
            disabled=True  # Disabled until step validation passes
        )
        self.next_btn.add_widget(MDButtonText(text="Next Step"))
        self.next_btn.bind(on_release=self.handle_next)
        self.bottom_bar.add_widget(self.next_btn)
        self.main_layout.add_widget(self.bottom_bar)

        self.add_widget(self.main_layout)

    def on_enter(self):
        """Called when screen is displayed. Syncs with ViewModel."""
        if self.vm:
            self.vm.bind(current_step=self.render_step)
            self.vm.bind(progress=self.update_progress)
            self.vm.bind(can_move_next=self.toggle_next_button)
            # Initial render
            self.render_step(None, self.vm.current_step)
            self.update_progress(None, self.vm.progress)

    def render_step(self, instance, step_model):
        """Clears the container and injects the new step UI."""
        self.step_container.clear_widgets()
        
        # The Step Factory returns an M3 widget based on step.type
        step_widget = get_step_widget(step_model, self.vm)
        self.step_container.add_widget(step_widget)
        
        # Reset scroll to top for new content
        self.scroll.scroll_y = 1

    def update_progress(self, instance, value):
        self.progress_bar.value = value

    def toggle_next_button(self, instance, value):
        self.next_btn.disabled = not value

    def handle_next(self, *args):
        if self.vm:
            if self.vm.is_last_step:
                # Handle module completion
                MDApp.get_running_app().change_screen("dashboard")
            else:
                self.vm.next_step()

    def go_back(self):
        MDApp.get_running_app().change_screen("dashboard", direction="right")