from kivymd.app import MDApp
from kivymd.app import MDApp
from kivymd.uix.navigationdrawer import (
    MDNavigationDrawer, 
    MDNavigationDrawerMenu, 
    MDNavigationDrawerItem,
    MDNavigationDrawerLabel
)
from kivymd.uix.screenmanager import MDScreenManager
from app.views.dashboard_screen import DashboardScreen
from kivymd.uix.screenmanager import MDScreenManager
from app.views.login_screen import LoginScreen
from app.views.dashboard_screen import DashboardScreen
from kivy.uix.screenmanager import SlideTransition as MDSlideTransition
from kivy.uix.screenmanager import FadeTransition as  MDFadeTransition
from app.services.auth_service import AuthService
from kivy.core.window import Window


class MainApp(MDApp):
    def build(self):
        # 1. Configure Material 3 Theme
        self.theme_cls.theme_style = "Light"  # or "Dark"
        self.theme_cls.primary_palette = "Indigo" 
        
        # 2. Set the Material Style explicitly to M3
        # In KivyMD 2.0, M3 is usually the default, but good to set.
        self.theme_cls.material_style = "M3"
        self.theme_cls.primary_palette = "Indigo"
        self.theme_cls.theme_style = "Light"

        self.sm = MDScreenManager()
        # Inside MainApp.build()
        self.auth_service = AuthService()
        self.login_vm = LoginViewModel(auth_service=self.auth_service)

        login_screen = LoginScreen(name="login")
        login_screen.view_model = self.login_vm
        sm.add_widget(login_screen)

         # 3. Screen Management
        self.sm.add_widget(DashboardScreen(name="dashboard"))
        self.sm.add_widget(LoginScreen(name="login"))

        # Auto-login Logic
        if self.auth_service.is_authenticated():
            self.sm.current = "dashboard"
        else:
            self.sm.current = "login"

       
        
        
        
        return self.root_widget()

    def toggle_theme(self):
        """Helper to switch between light and dark modes."""
        self.theme_cls.theme_style = (
            "Dark" if self.theme_cls.theme_style == "Light" else "Light"
        )




    def root_widget(self):
        # The M3 way: A Screen containing the UI and the Drawer
        from kivymd.uix.screen import MDScreen
        
        root_screen = MDScreen()
        
        # Dashboard Content
        root_screen.add_widget(self.sm)
        
        # Navigation Drawer
        drawer = MDNavigationDrawer(id="nav_drawer", radius=(0, 16, 16, 0))
        drawer_menu = MDNavigationDrawerMenu()
        
        # Menu Items
        drawer_menu.add_widget(MDNavigationDrawerLabel(text="Main Menu"))
        
        dash_item = MDNavigationDrawerItem(
            icon="view-dashboard",
            text="Dashboard",
        )
        dash_item.bind(on_release=lambda x: self.change_screen("dashboard"))
        
        drawer_menu.add_widget(dash_item)
        drawer.add_widget(drawer_menu)
        
        root_screen.add_widget(drawer)
        self.drawer = drawer # Reference for toggling
        return root_screen

    def toggle_nav_drawer(self):
        self.drawer.set_state("toggle")

    def change_screen(self, screen_name):
        """
        Handles screen switching with configurable transitions.
        'slide' for hierarchy, 'fade' for mode changes.
        """
        if transition_type == "fade":
            self.sm.transition = MDFadeTransition()
        else:
            self.sm.transition = MDSlideTransition(direction=direction)
            
        self.sm.current = screen_name
        
        self.drawer.set_state("close")
    def on_start(self):
        EventLoop.window.bind(on_keyboard=self.hook_keyboard)

    def hook_keyboard(self, window, key, *args):
        if key == 27:  # 27 is the keycode for 'Escape' / Android 'Back'
            if self.sm.current == "lesson":
                self.change_screen("dashboard", direction="right")
                return True  # Consume the event
            elif self.sm.current == "dashboard":
                return False  # Let the system handle it (exit app)
        return False




if __name__ == "__main__":
    MainApp().run()