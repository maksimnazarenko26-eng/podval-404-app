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
            # Asphalt, sidewalks and a recognizable grid of city streets.
            Color(.075, .085, .095, 1)
            Rectangle(pos=(x, y), size=(w, h))
            Color(.14, .15, .16, 1)
            Rectangle(pos=(x+w*.08,y),size=(w*.18,h))
            Rectangle(pos=(x+w*.42,y),size=(w*.16,h))
            Rectangle(pos=(x+w*.75,y),size=(w*.17,h))
            Rectangle(pos=(x,y+h*.43),size=(w,h*.18))
            Color(.20,.20,.19,1)
            Line(points=[x,y+h*.52,x+w,y+h*.52],width=1)
            Line(points=[x+w*.50,y,x+w*.50,y+h],width=1)
            # Buildings with varied silhouettes, roofs and warm/cool windows.
            buildings=[(.02,.66,.12,.30),(.16,.70,.09,.26),(.30,.64,.10,.32),(.56,.69,.13,.27),(.70,.62,.11,.34),(.86,.70,.12,.26),(.02,.08,.10,.27),(.30,.08,.10,.28),(.57,.08,.12,.27),(.86,.08,.11,.28)]
            for i,(bx,by,bw,bh) in enumerate(buildings):
                shade=.12+(i%3)*.025
                Color(shade,shade+.015,shade+.035,1)
                Rectangle(pos=(x+w*bx,y+h*by),size=(w*bw,h*bh))
                Color(.24,.25,.28,1)
                Line(rectangle=(x+w*bx,y+h*by,w*bw,h*bh),width=1)
                # Lit windows in amber, teal and muted rose.
                for row in range(2,6):
                    for col in range(1,4):
                        if (row+col+i)%3==0:
                            Color(.78,.48,.20,1)
                        elif (row*col+i)%4==0:
                            Color(.22,.55,.58,1)
                        else:
                            Color(.22,.24,.28,1)
                        Rectangle(pos=(x+w*(bx+bw*col/4),y+h*(by+bh*row/7)),size=(w*bw*.09,h*bh*.07))
            # Sidewalk markings and broken lane dashes.
            Color(.34,.34,.31,1)
            for k in range(7):
                Rectangle(pos=(x+w*(.34+k*.045),y+h*.505),size=(w*.022,h*.012))
            Color(.12,.35,.37,1)
            Line(points=[x+w*.04,y+h*.58,x+w*.12,y+h*.58],width=2)
            Color(.45,.18,.20,1)
            Line(points=[x+w*.78,y+h*.40,x+w*.94,y+h*.40],width=2)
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

        self.world = GameWorld(size_hint=(1,1), pos_hint={"x":0,"y":0})
        self.game_screen.add_widget(self.world)
        self.game_screen.add_widget(Label(text="ГОРОД\\n[пустая тестовая локация]", markup=True,
            font_size="14sp", color=(.65,.68,.72,1), size_hint=(.28,.10),
            pos_hint={"x":.02,"top":.97}))

        controls = FloatLayout(size_hint=(1,1), pos_hint={"x":0,"y":0})
        # Compact movement pad tucked into the lower-left corner.
        self.add_move_button(controls, "↑", .105, .155, 0, .035)
        self.add_move_button(controls, "←", .055, .085, -.035, 0)
        self.add_move_button(controls, "↓", .105, .025, 0, -.035)
        self.add_move_button(controls, "→", .155, .085, .035, 0)
        back = Button(text="НАЗАД", size_hint=(.13,.09), pos_hint={"right":.98,"top":.96},
            font_size="13sp", color=(.78,.78,.8,1), background_normal="",
            background_color=(.10,.10,.12,1))
        back.bind(on_release=self.return_to_menu)
        controls.add_widget(back)
        self.game_screen.add_widget(controls)
        self.root.clear_widgets()
        self.root.add_widget(self.game_screen)

    def add_move_button(self, parent, caption, cx, cy, dx, dy):
        btn = Button(text=caption, size_hint=(.075,.075),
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
