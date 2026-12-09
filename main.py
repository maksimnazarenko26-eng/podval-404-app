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
            # Deep blue-black night sky and distant haze.
            Color(.018, .025, .038, 1)
            Rectangle(pos=(x, y), size=(w, h))
            Color(.035, .045, .060, 1)
            Rectangle(pos=(x, y+h*.72), size=(w, h*.28))
            Color(.055, .065, .075, .55)
            Rectangle(pos=(x, y+h*.48), size=(w, h*.10))

            # City blocks: layered facades, rooftop silhouettes, ledges and windows.
            blocks = [
                (.015,.69,.115,.28),(.145,.73,.105,.24),(.275,.67,.105,.30),
                (.535,.70,.115,.27),(.675,.66,.115,.31),(.825,.72,.145,.25),
                (.015,.075,.105,.27),(.145,.065,.115,.29),(.275,.075,.105,.27),
                (.535,.07,.12,.28),(.675,.065,.115,.29),(.825,.075,.145,.27)
            ]
            for i,(bx,by,bw,bh) in enumerate(blocks):
                # building shadow and main wall
                Color(.025,.030,.040,1)
                Rectangle(pos=(x+w*(bx-.008),y+h*(by-.012)),size=(w*(bw+.016),h*(bh+.018)))
                wall = [(.075,.085,.10),(.09,.085,.09),(.065,.075,.09),(.105,.095,.10)][i%4]
                Color(*wall,1)
                Rectangle(pos=(x+w*bx,y+h*by),size=(w*bw,h*bh))
                # facade side panel, subtle roof lip and horizontal floor bands
                Color(.045,.05,.065,1)
                Rectangle(pos=(x+w*(bx+bw*.78),y+h*by),size=(w*bw*.22,h*bh))
                Color(.16,.17,.19,1)
                Rectangle(pos=(x+w*(bx-.006),y+h*(by+bh-.012)),size=(w*(bw+.012),h*.012))
                Color(.13,.14,.16,.8)
                for band in range(1,5):
                    Line(points=[x+w*bx,y+h*(by+bh*band/5),x+w*(bx+bw),y+h*(by+bh*band/5)],width=.7)
                # windows, alternating cold dark glass and occasional amber light
                for row in range(5):
                    for col in range(4):
                        wx=bx+bw*(.12+col*.205)
                        wy=by+bh*(.13+row*.155)
                        if (i*7+row*3+col*5)%7 in (0,1):
                            Color(.55,.31,.13,1)
                        elif (i+row+col)%5==0:
                            Color(.20,.38,.43,1)
                        else:
                            Color(.025,.045,.065,1)
                        Rectangle(pos=(x+w*wx,y+h*wy),size=(w*bw*.105,h*bh*.085))
                        Color(.18,.20,.22,.8)
                        Line(rectangle=(x+w*wx,y+h*wy,w*bw*.105,h*bh*.085),width=.55)
                # rooftop antennas / vents
                Color(.11,.12,.14,1)
                Line(points=[x+w*(bx+bw*.30),y+h*(by+bh),x+w*(bx+bw*.30),y+h*(by+bh+.025)],width=1)
                Rectangle(pos=(x+w*(bx+bw*.55),y+h*(by+bh+.005)),size=(w*bw*.13,h*.018))

            # Street asphalt with intersecting roads and worn lane markings.
            # Keep the asphalt only on the actual road lanes; don't paint over the city blocks.
            Color(.085,.095,.10,1)
            Rectangle(pos=(x+w*.075,y),size=(w*.19,h))
            Rectangle(pos=(x+w*.405,y),size=(w*.19,h))
            Rectangle(pos=(x+w*.735,y),size=(w*.19,h))
            Rectangle(pos=(x,y+h*.405),size=(w,h*.19))
            # sidewalks and curb strips
            Color(.19,.19,.18,1)
            for sx in [.075,.265,.405,.595,.735,.925]:
                Rectangle(pos=(x+w*(sx-.008),y),size=(w*.008,h))
                Rectangle(pos=(x+w*(sx),y),size=(w*.006,h))
            Rectangle(pos=(x,y+h*.397),size=(w,h*.008))
            Rectangle(pos=(x,y+h*.595),size=(w,h*.008))
            Color(.27,.27,.25,.7)
            Line(points=[x,y+h*.50,x+w,y+h*.50],width=1)
            Line(points=[x+w*.50,y,x+w*.50,y+h],width=1)
            # faded dashed markings
            Color(.34,.32,.27,.48)
            for k in range(12):
                Rectangle(pos=(x+w*(.31+k*.032),y+h*.496),size=(w*.014,h*.006))
            # asphalt scars, cracks and patchwork
            Color(.025,.032,.038,1)
            cracks=[(.12,.20,.16,.235),(.61,.31,.67,.28),(.80,.76,.86,.72),(.20,.56,.25,.60),(.47,.16,.51,.20),(.70,.45,.74,.42),(.34,.84,.38,.80)]
            for ax,ay,bx,by in cracks:
                Line(points=[x+w*ax,y+h*ay,x+w*((ax+bx)*.5),y+h*((ay+by)*.5),x+w*bx,y+h*by],width=1.15)
            Color(.11,.13,.14,1)
            for px,py,pw,ph in [(.11,.24,.035,.014),(.59,.22,.045,.018),(.79,.68,.04,.013),(.37,.59,.03,.012),(.50,.80,.05,.016)]:
                Rectangle(pos=(x+w*px,y+h*py),size=(w*pw,h*ph))

            # Rain puddles: layered reflections, muted and uneven.
            for px,py,pw,ph in [(.18,.36,.075,.025),(.64,.61,.06,.018),(.82,.31,.045,.014),(.43,.72,.052,.018)]:
                Color(.025,.075,.09,.72)
                Ellipse(pos=(x+w*px,y+h*py),size=(w*pw,h*ph))
                Color(.22,.32,.34,.30)
                Line(ellipse=(x+w*px,y+h*py,w*pw,h*ph),width=.7)
                Color(.28,.38,.40,.22)
                Line(points=[x+w*(px+pw*.18),y+h*(py+ph*.60),x+w*(px+pw*.55),y+h*(py+ph*.72)],width=.7)

            # Small deserted house landmark with a layered roof, siding and warm porch glow.
            hx=x+w*.30; hy=y+h*.635; hw=w*.105; hh=h*.315
            # glow cast around porch
            Color(.72,.39,.14,.07)
            Ellipse(pos=(hx+hw*.38,hy+hh*.18),size=(w*.09,h*.13))
            Color(.11,.085,.08,1)
            Rectangle(pos=(hx-w*.008,hy-h*.008),size=(hw+w*.016,hh+h*.012))
            Color(.20,.16,.15,1)
            Rectangle(pos=(hx,hy),size=(hw,hh))
            # roof shape and roof shadow
            Color(.055,.045,.05,1)
            Line(points=[hx-w*.018,hy+hh,hx+hw*.50,hy+hh+h*.075,hx+hw+w*.018,hy+hh],width=3)
            Color(.24,.13,.13,1)
            Line(points=[hx-w*.012,hy+hh,hx+hw*.50,hy+hh+h*.060,hx+hw+w*.012,hy+hh],width=2)
            # siding strokes
            Color(.29,.22,.20,.65)
            for sl in range(1,7):
                Line(points=[hx+w*.006,hy+hh*sl/7,hx+hw-w*.006,hy+hh*sl/7],width=.6)
            # windows and door
            Color(.025,.04,.05,1)
            Rectangle(pos=(hx+hw*.12,hy+hh*.48),size=(hw*.23,hh*.22))
            Rectangle(pos=(hx+hw*.65,hy+hh*.48),size=(hw*.23,hh*.22))
            Color(.28,.43,.45,1)
            Line(rectangle=(hx+hw*.12,hy+hh*.48,hw*.23,hh*.22),width=1)
            Line(points=[hx+hw*.235,hy+hh*.48,hx+hw*.235,hy+hh*.70],width=.7)
            Line(rectangle=(hx+hw*.65,hy+hh*.48,hw*.23,hh*.22),width=1)
            Color(.065,.055,.055,1)
            Rectangle(pos=(hx+hw*.37,hy),size=(hw*.26,hh*.34))
            Color(.62,.35,.14,1)
            Ellipse(pos=(hx+hw*.56,hy+hh*.16),size=(w*.006,h*.009))
            # porch step and lamp
            Color(.24,.23,.22,1)
            Rectangle(pos=(hx+hw*.25,hy-h*.018),size=(hw*.50,h*.018))
            Color(.82,.52,.22,1)
            Ellipse(pos=(hx+hw*.82,hy+hh*.32),size=(w*.012,h*.018))
            Color(.85,.52,.20,.12)
            Ellipse(pos=(hx+hw*.68,hy+hh*.24),size=(w*.045,h*.06))

            # Additional abandoned homes across the blocks (decorative, not inspectable yet).
            for ax,ay,aw,ah,roof_color,wall_color in [
                (.075,.705,.075,.18,(.13,.09,.095),(.12,.105,.105)),
                (.205,.735,.060,.15,(.08,.075,.085),(.09,.09,.10)),
                (.555,.705,.070,.19,(.11,.075,.08),(.13,.105,.10)),
                (.705,.685,.065,.17,(.075,.085,.09),(.10,.11,.12)),
                (.855,.745,.075,.14,(.12,.09,.075),(.12,.105,.09)),
                (.055,.105,.070,.16,(.08,.075,.08),(.10,.09,.10)),
                (.565,.105,.075,.17,(.10,.075,.075),(.12,.10,.10)),
                (.845,.105,.075,.16,(.075,.085,.09),(.09,.10,.11))
            ]:
                # house wall, dark roof silhouette and lit/dark window squares
                Color(.018,.02,.025,1)
                Rectangle(pos=(x+w*(ax-.006),y+h*(ay-.008)),size=(w*(aw+.012),h*(ah+.012)))
                Color(*wall_color,1)
                Rectangle(pos=(x+w*ax,y+h*ay),size=(w*aw,h*ah))
                Color(*roof_color,1)
                Line(points=[x+w*(ax-.012),y+h*(ay+ah),x+w*(ax+aw*.5),y+h*(ay+ah+.035),x+w*(ax+aw+.012),y+h*(ay+ah)],width=2)
                Color(.045,.05,.06,1)
                Rectangle(pos=(x+w*(ax+aw*.12),y+h*(ay+ah*.48)),size=(w*aw*.22,h*ah*.20))
                Rectangle(pos=(x+w*(ax+aw*.62),y+h*(ay+ah*.48)),size=(w*aw*.22,h*ah*.20))
                Color(.25,.18,.14,.8)
                Line(rectangle=(x+w*(ax+aw*.12),y+h*(ay+ah*.48),w*aw*.22,h*ah*.20),width=.6)
                Color(.035,.03,.035,1)
                Rectangle(pos=(x+w*(ax+aw*.40),y+h*ay),size=(w*aw*.20,h*ah*.34))
                Color(.16,.17,.18,.7)
                for band in range(1,5):
                    Line(points=[x+w*ax,y+h*(ay+ah*band/5),x+w*(ax+aw),y+h*(ay+ah*band/5)],width=.5)

            # Lamp posts with stacked halo pools and a cold rim.
            for lx,ly in [(.22,.38),(.77,.58),(.48,.30),(.91,.43),(.12,.62)]:
                Color(.11,.12,.13,1)
                Line(points=[x+w*lx,y+h*ly,x+w*lx,y+h*(ly+.105)],width=2)
                Line(points=[x+w*lx,y+h*(ly+.105),x+w*(lx+.018),y+h*(ly+.115)],width=1.2)
                Color(.72,.48,.22,.045)
                Ellipse(pos=(x+w*lx-w*.065,y+h*(ly-.025)),size=(w*.13,h*.07))
                Color(.72,.48,.22,.075)
                Ellipse(pos=(x+w*lx-w*.035,y+h*(ly+.085)),size=(w*.07,h*.045))
                Color(.88,.62,.30,1)
                Ellipse(pos=(x+w*lx-w*.006,y+h*(ly+.105)-h*.006),size=(w*.012,h*.012))

            # Street furniture: bins, bollards, abandoned crate.
            for bx,by in [(.25,.40),(.73,.62),(.83,.35)]:
                Color(.035,.045,.05,1)
                Rectangle(pos=(x+w*bx,y+h*by),size=(w*.026,h*.038))
                Color(.16,.19,.20,1)
                Rectangle(pos=(x+w*(bx-.002),y+h*(by+.034)),size=(w*.030,h*.005))
                Color(.22,.24,.25,.8)
                Line(points=[x+w*(bx+.008),y+h*by,x+w*(bx+.008),y+h*(by+.032)],width=.6)
            Color(.08,.07,.065,1)
            Rectangle(pos=(x+w*.57,y+h*.39),size=(w*.028,h*.024))
            Color(.20,.17,.14,1)
            Line(rectangle=(x+w*.57,y+h*.39,w*.028,h*.024),width=.8)

            # Thin atmospheric fog veil keeps the scene moody.
            Color(.10,.13,.16,.10)
            Rectangle(pos=(x,y+h*.34),size=(w,h*.30))

            # Player marker: dark shadow, body, coat accent and ring.
            px=x+w*self.player_x; py=y+h*self.player_y
            Color(.012,.015,.02,.85)
            Ellipse(pos=(px-w*.027,py-h*.030),size=(w*.054,h*.027))
            Color(.56,.60,.63,1)
            Ellipse(pos=(px-w*.018,py-h*.018),size=(w*.036,h*.036))
            Color(.10,.13,.16,1)
            Ellipse(pos=(px-w*.012,py-h*.012),size=(w*.024,h*.024))
            Color(.38,.20,.16,1)
            Rectangle(pos=(px-w*.008,py-h*.014),size=(w*.016,h*.018))
            Color(.35,.38,.40,.75)
            Line(circle=(px,py,w*.033),width=1)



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
