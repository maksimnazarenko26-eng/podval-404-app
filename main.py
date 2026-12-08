from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, Line, Ellipse

Window.clearcolor = (0.025, 0.025, 0.03, 1)


class GameWorld(Widget):
    """First playable test area: a silent, dark city with simple movement."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.player_x = .50
        self.player_y = .48
        self.bind(pos=self.redraw, size=self.redraw)
        self.redraw()

    def move_player(self, dx, dy):
        self.player_x = max(.06, min(.94, self.player_x + dx))
        self.player_y = max(.08, min(.88, self.player_y + dy))
        self.redraw()

    def redraw(self, *_):
        self.canvas.clear()
        x, y, w, h = self.x, self.y, self.width, self.height
        if w <= 0 or h <= 0:
            return
        with self.canvas:
            # Dark, empty city ground.
            Color(.035, .035, .04, 1)
            Rectangle(pos=(x, y), size=(w, h))
            # Distant buildings and broken street outlines.
            Color(.10, .10, .12, 1)
            Rectangle(pos=(x + w*.04, y + h*.62), size=(w*.19, h*.30))
            Rectangle(pos=(x + w*.29, y + h*.70), size=(w*.16, h*.22))
            Rectangle(pos=(x + w*.69, y + h*.66), size=(w*.25, h*.26))
            Rectangle(pos=(x + w*.08, y + h*.20), size=(w*.22, h*.20))
            Rectangle(pos=(x + w*.72, y + h*.18), size=(w*.18, h*.24))
            Color(.17, .17, .19, 1)
            Line(points=[x+w*.02, y+h*.53, x+w*.98, y+h*.53], width=1.2)
            Line(points=[x+w*.52, y+h*.10, x+w*.52, y+h*.93], width=1.2)
            # Player marker.
            px = x + w*self.player_x
            py = y + h*self.player_y
            Color(.72, .72, .75, 1)
            Ellipse(pos=(px-w*.025, py-h*.025), size=(w*.05, h*.05))
            Color(.28, .28, .30, 1)
            Line(circle=(px, py, w*.032), width=1)


class Podval404App(App):
    def build(self):
        self.menu_screen = self.create_menu()
        return self.menu_screen

    def create_menu(self):
        root = FloatLayout()
        with root.canvas.before:
            Color(.025, .025, .03, 1)
            self.bg = Rectangle(pos=root.pos, size=root.size)
            Color(.12, .12, .14, 1)
            self.pipe1 = Line(points=[0, Window.height*.91, Window.width, Window.height*.91], width=4)
            self.pipe2 = Line(points=[Window.width*.08, Window.height*.84, Window.width*.08, Window.height], width=3)
            Color(.08, .08, .09, 1)
            self.floor = Line(points=[0, Window.height*.12, Window.width, Window.height*.12], width=2)
        root.bind(size=self._update_bg, pos=self._update_bg)

        root.add_widget(Label(text="[b]ПОДВАЛ[/b]\\n[b]404[/b]", markup=True,
            font_size="48sp", color=(.72,.72,.75,1), halign="center", valign="middle",
            size_hint=(.9,.36), pos_hint={"center_x":.5,"top":.88}))
        root.add_widget(Label(text="ЗДЕСЬ ВСЕГДА ТЕМНО…", font_size="13sp",
            color=(.38,.38,.41,1), size_hint=(.8,.06), pos_hint={"center_x":.5,"top":.52}))
        root.add_widget(Label(text="Привету привет от привета\\nс дальних приветов.",
            font_size="12sp", color=(.42,.42,.45,1), halign="right",
            size_hint=(.9,.08), pos_hint={"right":.96,"y":.015}))

        menu = BoxLayout(orientation="vertical", spacing=12, size_hint=(.78,.34),
            pos_hint={"center_x":.5,"y":.14})
        for caption, action in [("ИГРАТЬ", self.start_game),
            ("ПРОДОЛЖИТЬ", self.continue_game), ("НАСТРОЙКИ", self.settings),
            ("ВЫХОД", self.exit_game)]:
            btn = Button(text=caption, font_size="18sp", color=(.82,.82,.85,1),
                background_normal="", background_down="", background_color=(.09,.09,.11,1))
            btn.bind(on_release=action)
            menu.add_widget(btn)
        root.add_widget(menu)
        return root

    def _update_bg(self, instance, value):
        self.bg.pos = instance.pos
        self.bg.size = instance.size
        self.pipe1.points = [0, instance.height*.91, instance.width, instance.height*.91]
        self.pipe2.points = [instance.width*.08, instance.height*.84, instance.width*.08, instance.height]
        self.floor.points = [0, instance.height*.12, instance.width, instance.height*.12]

    def show_popup(self, title, message):
        content = Label(text=message, color=(.82,.82,.85,1), halign="center", valign="middle")
        Popup(title=title, content=content, size_hint=(.85,.35),
            background_color=(.08,.08,.1,1)).open()

    def start_game(self, *_):
        self.game_screen = FloatLayout()
        with self.game_screen.canvas.before:
            Color(.025,.025,.03,1)
            self.game_bg = Rectangle(pos=self.game_screen.pos, size=self.game_screen.size)
        self.game_screen.bind(pos=self._update_game_bg, size=self._update_game_bg)

        self.world = GameWorld(size_hint=(1,.78), pos_hint={"x":0,"top":1})
        self.game_screen.add_widget(self.world)
        self.game_screen.add_widget(Label(text="ГОРОД\\n[пустая тестовая локация]", markup=True,
            font_size="16sp", color=(.55,.55,.58,1), size_hint=(.5,.12),
            pos_hint={"x":.03,"top":.98}))

        controls = FloatLayout(size_hint=(1,.25), pos_hint={"x":0,"y":0})
        self.add_move_button(controls, "↑", .5, .68, 0, .045)
        self.add_move_button(controls, "←", .30, .38, -.045, 0)
        self.add_move_button(controls, "↓", .5, .08, 0, -.045)
        self.add_move_button(controls, "→", .70, .38, .045, 0)
        back = Button(text="НАЗАД", size_hint=(.24,.22), pos_hint={"right":.97,"top":.96},
            font_size="13sp", color=(.78,.78,.8,1), background_normal="",
            background_color=(.10,.10,.12,1))
        back.bind(on_release=self.return_to_menu)
        controls.add_widget(back)
        self.game_screen.add_widget(controls)
        self.root.clear_widgets()
        self.root.add_widget(self.game_screen)

    def add_move_button(self, parent, caption, cx, cy, dx, dy):
        btn = Button(text=caption, size_hint=(.19,.30),
            pos_hint={"center_x":cx,"center_y":cy}, font_size="24sp",
            color=(.82,.82,.85,1), background_normal="", background_down="",
            background_color=(.12,.12,.14,1))
        btn.bind(on_release=lambda *_: self.world.move_player(dx,dy))
        parent.add_widget(btn)

    def _update_game_bg(self, instance, value):
        self.game_bg.pos = instance.pos
        self.game_bg.size = instance.size

    def return_to_menu(self, *_):
        self.root.clear_widgets()
        self.root.add_widget(self.menu_screen)

    def continue_game(self, *_):
        self.show_popup("Продолжить", "Пока нет сохранения.\\nСкоро появится!")

    def settings(self, *_):
        self.show_popup("Настройки", "Настройки появятся в следующих обновлениях.")

    def exit_game(self, *_):
        self.stop()


if __name__ == "__main__":
    Podval404App().run()
