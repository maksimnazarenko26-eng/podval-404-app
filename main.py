from kivy.app import App
from kivy.clock import Clock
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
    """Dark city prototype with a nearby house landmark."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.player_x = .50
        self.player_y = .48
        self.house_x = .35
        self.house_y = .80
        self.bind(pos=self.redraw, size=self.redraw)
        self.redraw()

    def move_player(self, dx, dy):
        self.player_x = max(.04, min(.96, self.player_x + dx))
        self.player_y = max(.06, min(.94, self.player_y + dy))
        self.redraw()
        if hasattr(App.get_running_app(), "refresh_inspect_button"):
            App.get_running_app().refresh_inspect_button()

    def near_house(self):
        return ((self.player_x-self.house_x)**2 + (self.player_y-self.house_y)**2) ** .5 < .13

    def redraw(self, *_):
        self.canvas.clear()
        x, y, w, h = self.x, self.y, self.width, self.height
        if w <= 0 or h <= 0:
            return
        with self.canvas:
            # Asphalt base and intersecting streets.
            Color(.065, .075, .085, 1)
            Rectangle(pos=(x,y), size=(w,h))
            Color(.13,.14,.15,1)
            Rectangle(pos=(x+w*.08,y),size=(w*.18,h))
            Rectangle(pos=(x+w*.42,y),size=(w*.16,h))
            Rectangle(pos=(x+w*.75,y),size=(w*.17,h))
            Rectangle(pos=(x,y+h*.43),size=(w,h*.18))
            Color(.20,.20,.19,1)
            Line(points=[x,y+h*.52,x+w,y+h*.52],width=1)
            Line(points=[x+w*.50,y,x+w*.50,y+h],width=1)
            # Broken road dashes, cracks, drains and puddles.
            Color(.34,.34,.31,1)
            for k in range(9):
                Rectangle(pos=(x+w*(.32+k*.045),y+h*.505),size=(w*.018,h*.009))
            Color(.10,.12,.13,1)
            for pts in [(.12,.20,.17,.23),(.62,.30,.68,.27),(.81,.76,.86,.73),(.21,.57,.25,.60)]:
                Line(points=[x+w*pts[0],y+h*pts[1],x+w*pts[2],y+h*pts[3]],width=1.2)
            Color(.08,.22,.24,1)
            Ellipse(pos=(x+w*.19,y+h*.37),size=(w*.055,h*.018))
            Ellipse(pos=(x+w*.68,y+h*.60),size=(w*.04,h*.012))
            # Building silhouettes with window lights.
            buildings=[(.02,.66,.12,.30),(.16,.70,.09,.26),(.30,.64,.10,.32),(.56,.69,.13,.27),(.70,.62,.11,.34),(.86,.70,.12,.26),(.02,.08,.10,.27),(.30,.08,.10,.28),(.57,.08,.12,.27),(.86,.08,.11,.28)]
            for i,(bx,by,bw,bh) in enumerate(buildings):
                shade=.12+(i%3)*.025
                Color(shade,shade+.015,shade+.035,1)
                Rectangle(pos=(x+w*bx,y+h*by),size=(w*bw,h*bh))
                Color(.24,.25,.28,1)
                Line(rectangle=(x+w*bx,y+h*by,w*bw,h*bh),width=1)
                for row in range(2,6):
                    for col in range(1,4):
                        if (row+col+i)%3==0:
                            Color(.78,.48,.20,1)
                        elif (row*col+i)%4==0:
                            Color(.22,.55,.58,1)
                        else:
                            Color(.22,.24,.28,1)
                        Rectangle(pos=(x+w*(bx+bw*col/4),y+h*(by+bh*row/7)),size=(w*bw*.09,h*bh*.07))
            # The house: roof, doorway, steps and a dim porch lamp.
            hx=x+w*.30; hy=y+h*.64; hw=w*.10; hh=h*.32
            Color(.24,.17,.16,1)
            Line(points=[hx-w*.012,hy+hh,hx+hw*.5,hy+hh+h*.045,hx+hw+w*.012,hy+hh],width=2)
            Color(.08,.075,.08,1)
            Rectangle(pos=(hx+hw*.37,hy),size=(hw*.26,hh*.27))
            Color(.55,.30,.12,1)
            Ellipse(pos=(hx+hw*.78,hy+hh*.29),size=(w*.012,h*.018))
            Color(.68,.42,.18,.22)
            Ellipse(pos=(hx+hw*.68,hy+hh*.25),size=(w*.055,h*.06))
            Color(.28,.27,.25,1)
            Rectangle(pos=(hx+hw*.25,hy-h*.018),size=(hw*.5,h*.018))
            # Street lamps and soft light pools.
            for lx,ly in [(.22,.38),(.77,.58),(.48,.30),(.91,.43)]:
                Color(.20,.20,.19,1)
                Line(points=[x+w*lx,y+h*ly,x+w*lx,y+h*(ly+.10)],width=1.4)
                Color(.82,.58,.27,1)
                Ellipse(pos=(x+w*lx-w*.006,y+h*(ly+.10)-h*.006),size=(w*.012,h*.012))
                Color(.65,.42,.18,.08)
                Ellipse(pos=(x+w*lx-w*.035,y+h*ly-h*.012),size=(w*.07,h*.035))
            # Small rubbish bins along the sidewalk.
            for bx,by in [(.25,.40),(.73,.62),(.83,.35)]:
                Color(.10,.13,.14,1)
                Rectangle(pos=(x+w*bx,y+h*by),size=(w*.025,h*.035))
                Color(.24,.28,.29,1)
                Line(points=[x+w*bx,y+h*by+h*.035,x+w*(bx+.025),y+h*by+h*.035],width=1)
            # Player marker.
            px=x+w*self.player_x; py=y+h*self.player_y
            Color(.72,.72,.75,1)
            Ellipse(pos=(px-w*.025,py-h*.025),size=(w*.05,h*.05))
            Color(.28,.28,.30,1)
            Line(circle=(px,py,w*.032),width=1)


class Podval404App(App):
    def build(self):
        self.menu_screen = self.create_menu()
        return self.menu_screen

    def create_menu(self):
        root=FloatLayout()
        with root.canvas.before:
            Color(.025,.025,.03,1)
            self.bg=Rectangle(pos=root.pos,size=root.size)
            Color(.12,.12,.14,1)
            self.pipe1=Line(points=[0,Window.height*.91,Window.width,Window.height*.91],width=4)
            self.pipe2=Line(points=[Window.width*.08,Window.height*.84,Window.width*.08,Window.height],width=3)
            Color(.08,.08,.09,1)
            self.floor=Line(points=[0,Window.height*.12,Window.width,Window.height*.12],width=2)
        root.bind(size=self._update_bg,pos=self._update_bg)
        root.add_widget(Label(text="[b]ПОДВАЛ[/b]\\n[b]404[/b]",markup=True,font_size="48sp",
            color=(.72,.72,.75,1),halign="center",valign="middle",size_hint=(.9,.36),pos_hint={"center_x":.5,"top":.88}))
        root.add_widget(Label(text="ЗДЕСЬ ВСЕГДА ТЕМНО…",font_size="13sp",color=(.38,.38,.41,1),
            size_hint=(.8,.06),pos_hint={"center_x":.5,"top":.52}))
        root.add_widget(Label(text="Привету привет от привета\\nс дальних приветов.",font_size="12sp",
            color=(.42,.42,.45,1),halign="right",size_hint=(.9,.08),pos_hint={"right":.96,"y":.015}))
        menu=BoxLayout(orientation="vertical",spacing=12,size_hint=(.78,.34),pos_hint={"center_x":.5,"y":.14})
        for caption,action in [("ИГРАТЬ",self.start_game),("ПРОДОЛЖИТЬ",self.continue_game),
            ("НАСТРОЙКИ",self.settings),("ВЫХОД",self.exit_game)]:
            btn=Button(text=caption,font_size="18sp",color=(.82,.82,.85,1),background_normal="",
                background_down="",background_color=(.09,.09,.11,1))
            btn.bind(on_release=action); menu.add_widget(btn)
        root.add_widget(menu)
        return root

    def _update_bg(self,instance,value):
        self.bg.pos=instance.pos; self.bg.size=instance.size
        self.pipe1.points=[0,instance.height*.91,instance.width,instance.height*.91]
        self.pipe2.points=[instance.width*.08,instance.height*.84,instance.width*.08,instance.height]
        self.floor.points=[0,instance.height*.12,instance.width,instance.height*.12]

    def show_popup(self,title,message):
        content=Label(text=message,color=(.82,.82,.85,1),halign="center",valign="middle")
        Popup(title=title,content=content,size_hint=(.85,.35),background_color=(.08,.08,.1,1)).open()

    def start_game(self,*_):
        self.game_screen=FloatLayout()
        with self.game_screen.canvas.before:
            Color(.025,.025,.03,1)
            self.game_bg=Rectangle(pos=self.game_screen.pos,size=self.game_screen.size)
        self.game_screen.bind(pos=self._update_game_bg,size=self._update_game_bg)
        self.world=GameWorld(size_hint=(1,1),pos_hint={"x":0,"y":0})
        self.game_screen.add_widget(self.world)
        self.game_screen.add_widget(Label(text="ГОРОД\\n[пустая тестовая локация]",markup=True,font_size="14sp",
            color=(.65,.68,.72,1),size_hint=(.28,.10),pos_hint={"x":.02,"top":.97}))
        controls=FloatLayout(size_hint=(1,1),pos_hint={"x":0,"y":0})
        self.move_events={}
        self.add_move_button(controls,"↑",.105,.155,0,.035)
        self.add_move_button(controls,"←",.055,.085,-.035,0)
        self.add_move_button(controls,"↓",.105,.025,0,-.035)
        self.add_move_button(controls,"→",.155,.085,.035,0)
        self.inspect_button=Button(text="ОСМОТРЕТЬ. А ВДРУГ ДОМ НЕ МЁРТВ?",size_hint=(.42,.09),
            pos_hint={"center_x":.5,"y":.035},font_size="13sp",color=(.88,.76,.60,1),
            background_normal="",background_down="",background_color=(.12,.10,.09,1),opacity=0,disabled=True)
        self.inspect_button.bind(on_release=self.inspect_house)
        controls.add_widget(self.inspect_button)
        back=Button(text="НАЗАД",size_hint=(.13,.09),pos_hint={"right":.98,"top":.96},font_size="13sp",
            color=(.78,.78,.8,1),background_normal="",background_color=(.10,.10,.12,1))
        back.bind(on_release=self.return_to_menu); controls.add_widget(back)
        self.game_screen.add_widget(controls)
        self.root.clear_widgets(); self.root.add_widget(self.game_screen)
        self.refresh_inspect_button()

    def add_move_button(self,parent,caption,cx,cy,dx,dy):
        btn=Button(text=caption,size_hint=(.075,.075),pos_hint={"center_x":cx,"center_y":cy},font_size="24sp",
            color=(.82,.82,.85,1),background_normal="",background_down="",background_color=(.12,.12,.14,1))
        def start_move(instance):
            self.world.move_player(dx*.45,dy*.45)
            self.move_events[instance]=Clock.schedule_interval(lambda dt:self.world.move_player(dx*.45,dy*.45),.085)
        def stop_move(instance,*args):
            event=self.move_events.pop(instance,None)
            if event: event.cancel()
        btn.bind(on_press=start_move,on_release=stop_move,on_leave=stop_move)
        parent.add_widget(btn)

    def refresh_inspect_button(self):
        if hasattr(self,"inspect_button") and hasattr(self,"world"):
            near=self.world.near_house()
            self.inspect_button.opacity=1 if near else 0
            self.inspect_button.disabled=not near

    def inspect_house(self,*_):
        if self.world.near_house():
            self.show_popup("Дом", "Ты осмотрел дом.\\nОн пока молчит. Подозрительно.")

    def _update_game_bg(self,instance,value):
        self.game_bg.pos=instance.pos; self.game_bg.size=instance.size

    def return_to_menu(self,*_):
        for event in getattr(self,"move_events",{}).values(): event.cancel()
        self.root.clear_widgets(); self.root.add_widget(self.menu_screen)

    def continue_game(self,*_):
        self.show_popup("Продолжить","Пока нет сохранения.\\nСкоро появится!")

    def settings(self,*_):
        self.show_popup("Настройки","Настройки появятся в следующих обновлениях.")

    def exit_game(self,*_):
        self.stop()


if __name__ == "__main__":
    Podval404App().run()
