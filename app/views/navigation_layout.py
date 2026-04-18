from kivymd.uix.navigationdrawer import MDNavigationDrawer
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.appbar import MDTopAppBar, MDTopAppBarLeadingButtonContainer, MDActionTopAppBarButton
from kivymd.uix.boxlayout import MDBoxLayout

class RootNavigationLayout(MDBoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        
        # 1. Top App Bar
        self.app_bar = MDTopAppBar(
            type="small",
            headline_text="Education Centre",
        )
        # Add Menu Button to open drawer
        leading_container = MDTopAppBarLeadingButtonContainer()
        menu_button = MDActionTopAppBarButton(icon="menu")
        menu_button.bind(on_release=lambda x: self.ids.nav_drawer.set_state("toggle"))
        leading_container.add_widget(menu_button)
        self.app_bar.add_widget(leading_container)
        
        self.add_widget(self.app_bar)
        
        # 2. Content Area (Screen Manager + Drawer)
        # In KivyMD 2.0, MDNavigationLayout is often implicit or handled via MDNavigationDrawer