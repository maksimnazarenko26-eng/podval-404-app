from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, Line

Window.clearcolor = (0.025, 0.025, 0.03, 1)


class Podval404App(App):
    def build(self):
        root = FloatLayout()

        # Dark concrete-like background with basement pipes and rough lines.
        with root.canvas.before:
            Color(0.025, 0.025, 0.03, 1)
            self.bg = Rectangle(pos=root.pos, size=root.size)
            Color(0.12, 0.12, 0.14, 1)
            self.pipe1 = Line(points=[0, Window.height * .91, Window.width,
                                      Window.height * .91], width=4)
            self.pipe2 = Line(points=[Window.width * .08, Window.height * .84,
                                      Window.width * .08, Window.height], width=3)
            Color(0.08, 0.08, 0.09, 1)
            self.floor = Line(points=[0, Window.height * .12,
                                     Window.width, Window.height * .12], width=2)

        root.bind(size=self._update_bg, pos=self._update_bg)

        # Graffiti-style title and basement inscriptions.
        root.add_widget(Label(
            text="[b]ПОДВАЛ[/b]\n[b]404[/b]",
            markup=True,
            font_size="48sp",
            color=(0.72, 0.72, 0.75, 1),
            halign="center",
            valign="middle",
            size_hint=(.9, .36),
            pos_hint={"center_x": .5, "top": .88}
        ))
        root.add_widget(Label(
            text="ЗДЕСЬ ВСЕГДА ТЕМНО…",
            font_size="13sp",
            color=(0.38, 0.38, 0.41, 1),
            size_hint=(.8, .06),
            pos_hint={"center_x": .5, "top": .52}
        ))
        root.add_widget(Label(
            text="Привету привет от привета\nс дальних приветов.",
            font_size="12sp",
            color=(0.42, 0.42, 0.45, 1),
            halign="right",
            size_hint=(.9, .08),
            pos_hint={"right": .96, "y": .015}
        ))

        menu = BoxLayout(
            orientation="vertical",
            spacing=12,
            size_hint=(.78, .34),
            pos_hint={"center_x": .5, "y": .14}
        )

        for caption, action in [
            ("ИГРАТЬ", self.start_game),
            ("ПРОДОЛЖИТЬ", self.continue_game),
            ("НАСТРОЙКИ", self.settings),
            ("ВЫХОД", self.exit_game),
        ]:
            btn = Button(
                text=caption,
                font_size="18sp",
                color=(0.82, 0.82, 0.85, 1),
                background_normal="",
                background_down="",
                background_color=(0.09, 0.09, 0.11, 1)
            )
            btn.bind(on_release=action)
            menu.add_widget(btn)

        root.add_widget(menu)
        return root

    def _update_bg(self, instance, value):
        self.bg.pos = instance.pos
        self.bg.size = instance.size
        self.pipe1.points = [0, instance.height * .91,
                             instance.width, instance.height * .91]
        self.pipe2.points = [instance.width * .08, instance.height * .84,
                             instance.width * .08, instance.height]
        self.floor.points = [0, instance.height * .12,
                             instance.width, instance.height * .12]

    def show_popup(self, title, message):
        content = Label(
            text=message,
            color=(0.82, 0.82, 0.85, 1),
            halign="center",
            valign="middle"
        )
        Popup(
            title=title,
            content=content,
            size_hint=(.85, .35),
            background_color=(.08, .08, .1, 1)
        ).open()

    def start_game(self, *_):
        self.show_popup("Подвал 404", "Основа приложения готова.\nПродолжение следует…")

    def continue_game(self, *_):
        self.show_popup("Продолжить", "Пока нет сохранения.\nСкоро появится!")

    def settings(self, *_):
        self.show_popup("Настройки", "Настройки появятся в следующих обновлениях.")

    def exit_game(self, *_):
        self.stop()


if __name__ == "__main__":
    Podval404App().run()
