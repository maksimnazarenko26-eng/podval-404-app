from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.055, 0.055, 0.065, 1)

class Podval404App(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=28, spacing=18)
        root.add_widget(Label(
            text="[b]ПОДВАЛ 404[/b]",
            markup=True,
            font_size="32sp",
            color=(0.9, 0.9, 0.92, 1),
            size_hint=(1, 0.35)
        ))
        root.add_widget(Label(
            text="Твоё место. Твои правила.\nДобро пожаловать в подвал.",
            font_size="18sp",
            halign="center",
            valign="middle",
            color=(0.72, 0.72, 0.76, 1)
        ))
        start = Button(
            text="Начать",
            font_size="20sp",
            size_hint=(1, 0.18),
            background_normal="",
            background_color=(0.22, 0.22, 0.27, 1)
        )
        start.bind(on_release=self.show_message)
        root.add_widget(start)
        root.add_widget(Label(
            text="Версия 0.1 • создаётся с нуля",
            font_size="12sp",
            color=(0.45, 0.45, 0.5, 1),
            size_hint=(1, 0.12)
        ))
        return root

    def show_message(self, *_):
        from kivy.uix.popup import Popup
        Popup(
            title="Подвал 404",
            content=Label(text="Основа приложения готова.\nПродолжение следует…"),
            size_hint=(0.85, 0.35)
        ).open()

if __name__ == "__main__":
    Podval404App().run()
