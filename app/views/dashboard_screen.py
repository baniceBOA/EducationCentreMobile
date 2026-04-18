from kivymd.uix.screen import MDScreen
from kivymd.uix.list import MDListItem, MDListItemHeadlineText, MDListItemSupportingText
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.list import MDList
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout

class DashboardScreen(MDScreen):
    def on_enter(self):
        # Trigger data fetch when screen is shown
        self.view_model.load_modules()

    def on_modules_changed(self, instance, value):
        """Callback triggered automatically when VM.modules updates."""
        list_container = self.ids.module_list
        list_container.clear_widgets()
        
        for item in value:
            list_item = MDListItem(
                MDListItemHeadlineText(text=item['title']),
                MDListItemSupportingText(text=f"Steps: {item.get('step_count', 0)}"),
                on_release=lambda x, m_id=item['id']: self.open_module(m_id)
            )
            list_container.add_widget(list_item)

    def open_module(self, module_id):
        # Logic to switch to LessonScreen and pass the module_id
        app = MDApp.get_running_app()
        app.change_screen("lesson")
        # You would then fetch the specific module data in LessonScreen


    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Main Layout
        self.container = MDBoxLayout(orientation="vertical")
        
        self.offline_indicator = MDBoxLayout(
            MDLabel(
                text="You are offline. Content is read-only.",
                role="label-small",
                halign="center",
                theme_text_color="Custom",
                text_color=(1, 1, 1, 1) # White text
            ),
            adaptive_height=True,
            md_bg_color=MDApp.get_running_app().theme_cls.error_color,
            height=0,
            opacity=0
        )
        self.ids.main_container.add_widget(self.offline_indicator, index=1)

        # Error Overlay (Hidden by default)
        self.error_layout = MDBoxLayout(
            orientation="vertical", 
            spacing="12dp",
            adaptive_height=True,
            pos_hint={"center_x": .5, "center_y": .5}
        )
        
        self.error_label = MDLabel(halign="center", theme_text_color="Error")
        
        self.retry_btn = MDButton(style="filled")
        self.retry_btn.add_widget(MDButtonText(text="Retry"))
        self.retry_btn.bind(on_release=lambda x: self.view_model.load_modules())
        
        self.error_layout.add_widget(self.error_label)
        self.error_layout.add_widget(self.retry_btn)
        
    def on_show_retry(self, instance, value):
        """Observer: value is a boolean from VM.show_retry"""
        if value:
            self.add_widget(self.error_layout)
            self.error_label.text = self.view_model.error_message
        else:
            self.remove_widget(self.error_layout)

    def on_is_loading(self, instance, value):
        """Observer: value is a boolean from VM.is_loading"""
        if value:
            self.ids.loading_indicator.start()
        else:
            self.ids.loading_indicator.stop()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Indicator bar at the top (initially height 0)
        
    def on_is_offline(self, instance, value):
        """Observer for ViewModel.is_offline"""
        if value:
            self.offline_indicator.height = "24dp"
            self.offline_indicator.opacity = 1
        else:
            self.offline_indicator.height = 0
            self.offline_indicator.opacity = 0