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
        # Collision/proximity rectangles correspond to the visible apartment blocks
        # and the small landmark house on the map (normalized coordinates).
        self.buildings = [
            (.006,.625,.062,.315),(.612,.625,.108,.315),(.934,.625,.060,.315),
            (.006,.055,.062,.315),(.278,.055,.108,.315),(.612,.055,.108,.315),(.934,.055,.060,.315),
            (.292,.635,.105,.315)
        ]
        self.bind(pos=self.redraw, size=self.redraw)
        self.redraw()

    def _blocked(self, px, py):
        # A small player radius plus a gap keeps the character outside walls.
        margin = .018
        for bx, by, bw, bh in self.buildings:
            if (bx-margin <= px <= bx+bw+margin and
                    by-margin <= py <= by+bh+margin):
                return True
        return False

    def move_player(self, dx, dy):
        nx = max(.025, min(.975, self.player_x + dx))
        ny = max(.035, min(.965, self.player_y + dy))
        # Axis-separated collision permits sliding along building walls.
        if not self._blocked(nx, self.player_y):
            self.player_x = nx
        if not self._blocked(self.player_x, ny):
            self.player_y = ny
        self.redraw()
        if hasattr(App.get_running_app(), "refresh_inspect_button"):
            App.get_running_app().refresh_inspect_button()

    def nearby_building(self):
        # Houses can be examined when standing close to any building edge.
        for index, (bx, by, bw, bh) in enumerate(self.buildings, start=1):
            closest_x = max(bx, min(self.player_x, bx+bw))
            closest_y = max(by, min(self.player_y, by+bh))
            distance = ((self.player_x-closest_x)**2 + (self.player_y-closest_y)**2) ** .5
            if distance < .075:
                return index
        return None

    def near_house(self):
        return self.nearby_building() is not None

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

            # Buildings arranged into clean blocks, with roads kept clear.
            blocks = [
                (.006,.625,.062,.315),(.612,.625,.108,.315),(.934,.625,.060,.315),
                (.006,.055,.062,.315),(.278,.055,.108,.315),(.612,.055,.108,.315),(.934,.055,.060,.315)
            ]
            palettes=[(.105,.095,.095),(.085,.095,.105),(.12,.105,.09),(.09,.085,.10),(.11,.10,.095),(.08,.095,.10),(.12,.11,.10)]
            for i,(bx,by,bw,bh) in enumerate(blocks):
                wall=palettes[i]
                Color(.008,.010,.015,1)
                Rectangle(pos=(x+w*(bx-.004),y+h*(by-.009)),size=(w*(bw+.008),h*(bh+.014)))
                Color(*wall,1)
                Rectangle(pos=(x+w*bx,y+h*by),size=(w*bw,h*bh))
                Color(max(.025,wall[0]-.025),max(.025,wall[1]-.025),max(.025,wall[2]-.025),1)
                Rectangle(pos=(x+w*(bx+bw*.78),y+h*by),size=(w*bw*.22,h*bh))
                Color(.16,.16,.17,1)
                Rectangle(pos=(x+w*(bx-.005),y+h*(by+bh-.009)),size=(w*(bw+.010),h*.009))
                Color(.10,.11,.12,.8)
                for band in range(1,5):
                    Line(points=[x+w*(bx+.005),y+h*(by+bh*band/5),x+w*(bx+bw*.77),y+h*(by+bh*band/5)],width=.65)
                rows=4
                cols=2 if bw<.08 else 3
                for row in range(rows):
                    for col in range(cols):
                        wx=bx+bw*(.13+col*(.68/max(1,cols-1)))
                        wy=by+bh*(.12+row*.19)
                        choice=(i*5+row*3+col*2)%11
                        if choice in (0,4): Color(.43,.24,.12,1)
                        elif choice==7: Color(.16,.30,.34,1)
                        else: Color(.018,.030,.043,1)
                        ww=bw*.19 if cols==2 else bw*.15
                        wh=bh*.105
                        Rectangle(pos=(x+w*wx,y+h*wy),size=(w*ww,h*wh))
                        Color(.17,.18,.19,.75)
                        Line(rectangle=(x+w*wx,y+h*wy,w*ww,h*wh),width=.55)
                        Color(.07,.08,.09,.8)
                        Line(points=[x+w*(wx+ww*.5),y+h*wy,x+w*(wx+ww*.5),y+h*(wy+wh)],width=.45)
                Color(.055,.065,.075,1)
                Rectangle(pos=(x+w*(bx+bw*.18),y+h*(by+bh+.004)),size=(w*bw*.20,h*.012))
                Color(.13,.14,.15,1)
                Line(points=[x+w*(bx+bw*.62),y+h*(by+bh),x+w*(bx+bw*.62),y+h*(by+bh+.025)],width=1)
                Line(points=[x+w*(bx+bw*.58),y+h*(by+bh+.018),x+w*(bx+bw*.66),y+h*(by+bh+.018)],width=.7)

            # Street asphalt with intersecting roads and worn lane markings.
            # Keep the asphalt only on the actual road lanes; don't paint over the city blocks.
            Color(.105,.115,.12,1)
            Rectangle(pos=(x+w*.075,y),size=(w*.19,h))
            Rectangle(pos=(x+w*.405,y),size=(w*.19,h))
            Rectangle(pos=(x+w*.735,y),size=(w*.19,h))
            Rectangle(pos=(x,y+h*.405),size=(w,h*.19))
            # sidewalks and curb strips
            Color(.22,.22,.21,1)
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

            # Abandoned wrecks, dead trees, rubble and grime: stylized 2D atmosphere.
            # Rusted cars are drawn as compact top-down silhouettes, keeping the current gameplay view.
            for cx,cy,cw,ch,rot in [(.115,.19,.075,.038,0),(.69,.44,.062,.032,0),(.84,.72,.055,.030,0),(.37,.31,.048,.026,0)]:
                Color(.018,.020,.022,.9)
                Rectangle(pos=(x+w*(cx-.004),y+h*(cy-.005)),size=(w*(cw+.008),h*(ch+.010)))
                Color(.105,.085,.075,1)
                Rectangle(pos=(x+w*cx,y+h*cy),size=(w*cw,h*ch))
                Color(.16,.12,.095,1)
                Rectangle(pos=(x+w*(cx+cw*.08),y+h*(cy+ch*.12)),size=(w*cw*.84,h*ch*.76))
                Color(.035,.045,.05,1)
                Rectangle(pos=(x+w*(cx+cw*.22),y+h*(cy+ch*.20)),size=(w*cw*.56,h*ch*.60))
                Color(.20,.17,.14,.8)
                Line(rectangle=(x+w*cx,y+h*cy,w*cw,h*ch),width=.8)
                Color(.045,.035,.03,1)
                for wheelx in [cx+cw*.12,cx+cw*.76]:
                    Rectangle(pos=(x+w*wheelx,y+h*(cy-.003)),size=(w*cw*.12,h*ch*.16))
                    Rectangle(pos=(x+w*wheelx,y+h*(cy+ch*.84)),size=(w*cw*.12,h*ch*.16))
                Color(.24,.13,.075,.65)
                Line(points=[x+w*(cx+cw*.12),y+h*(cy+ch*.18),x+w*(cx+cw*.30),y+h*(cy+ch*.30)],width=.8)
                Line(points=[x+w*(cx+cw*.62),y+h*(cy+ch*.65),x+w*(cx+cw*.84),y+h*(cy+ch*.82)],width=.7)

            # Bare trees with crooked branches, silhouetted against the gray city.
            for tx,ty,scale in [(.055,.55,.78),(.24,.72,.60),(.52,.60,.72),(.73,.78,.85),(.91,.57,.70),(.33,.43,.48)]:
                Color(.025,.027,.029,1)
                trunkw=w*.004*scale
                topy=ty+.13*scale
                Line(points=[x+w*tx,y+h*ty,x+w*(tx-.006*scale),y+h*(ty+.055*scale),x+w*(tx+.002*scale),y+h*topy],width=2.2*scale)
                branches=[
                    (tx+.002*scale,topy-.015*scale,tx-.025*scale,topy+.018*scale),
                    (tx-.003*scale,ty+.075*scale,tx+.025*scale,ty+.105*scale),
                    (tx-.004*scale,ty+.060*scale,tx-.030*scale,ty+.085*scale),
                    (tx+.001*scale,ty+.095*scale,tx+.018*scale,ty+.13*scale),
                    (tx-.006*scale,ty+.045*scale,tx+.012*scale,ty+.070*scale)]
                for ax,ay,bx,by in branches:
                    Line(points=[x+w*ax,y+h*ay,x+w*bx,y+h*by],width=1.15*scale)

            # Broken pavement chunks and scattered rubble along the road edges.
            for rx,ry,rw,rh in [(.285,.23,.018,.010),(.31,.27,.012,.008),(.60,.34,.020,.012),(.65,.38,.010,.007),(.76,.24,.016,.009),(.40,.61,.013,.008),(.54,.70,.019,.010),(.89,.39,.014,.008),(.22,.48,.012,.007),(.47,.29,.016,.009)]:
                Color(.055,.058,.060,1)
                Rectangle(pos=(x+w*rx,y+h*ry),size=(w*rw,h*rh))
                Color(.17,.16,.15,.65)
                Line(points=[x+w*rx,y+h*(ry+rh*.15),x+w*(rx+rw*.55),y+h*(ry+rh),x+w*(rx+rw),y+h*(ry+rh*.30)],width=.65)

            # Weathered stains and an extra cold fog layer near the horizon.
            Color(.025,.028,.032,.35)
            for sx,sy,sw,sh in [(.08,.68,.10,.06),(.61,.66,.12,.05),(.82,.58,.08,.07),(.35,.52,.11,.04),(.48,.84,.13,.035)]:
                Ellipse(pos=(x+w*sx,y+h*sy),size=(w*sw,h*sh))
            Color(.34,.36,.38,.055)
            Rectangle(pos=(x,y+h*.46),size=(w,h*.16))
            Color(.22,.24,.26,.045)
            Rectangle(pos=(x,y+h*.56),size=(w,h*.12))

            # Additional visual pass: damaged signs, boarded windows, cables and rain streaks.
            # Rusty street signs and bent poles add scale to the deserted streets.
            for sx, sy, sw, sh in [(.285,.58,.038,.022),(.605,.42,.045,.020),(.925,.50,.032,.018)]:
                Color(.025,.028,.03,1)
                Line(points=[x+w*(sx+.006),y+h*(sy-.045),x+w*(sx+.006),y+h*(sy+.018)],width=1.5)
                Color(.16,.13,.11,1)
                Rectangle(pos=(x+w*sx,y+h*sy),size=(w*sw,h*sh))
                Color(.28,.24,.19,.85)
                Line(rectangle=(x+w*sx,y+h*sy,w*sw,h*sh),width=.8)
                Color(.07,.075,.08,1)
                Line(points=[x+w*(sx+.004),y+h*(sy+.004),x+w*(sx+sw-.004),y+h*(sy+sh-.004)],width=.7)
                Line(points=[x+w*(sx+sw-.004),y+h*(sy+.004),x+w*(sx+.004),y+h*(sy+sh-.004)],width=.7)

            # Cable lines hanging between the dark apartment blocks.
            Color(.012,.016,.020,.9)
            for cable in [(.07,.91,.27,.87),(.72,.91,.93,.88),(.07,.12,.27,.16),(.72,.13,.93,.18)]:
                ax,ay,bx,by=cable
                Line(points=[x+w*ax,y+h*ay,x+w*((ax+bx)*.5),y+h*((ay+by)*.5-.018),x+w*bx,y+h*by],width=1.0)
            # Torn posters and peeling paint on several facades.
            for px,py,pw,ph in [(.018,.79,.018,.035),(.625,.75,.025,.042),(.945,.70,.014,.030),(.29,.18,.022,.034),(.64,.20,.020,.028)]:
                Color(.19,.16,.13,.72)
                Rectangle(pos=(x+w*px,y+h*py),size=(w*pw,h*ph))
                Color(.30,.27,.22,.42)
                Line(points=[x+w*px,y+h*(py+ph*.72),x+w*(px+pw*.6),y+h*(py+ph*.45),x+w*(px+pw),y+h*(py+ph*.9)],width=.7)
                Color(.045,.05,.055,.8)
                Line(points=[x+w*(px+pw*.2),y+h*py,x+w*(px+pw*.7),y+h*(py+ph*.35)],width=.6)

            # Thin rain streaks catch the faint street lighting.
            Color(.24,.29,.32,.16)
            for rx,ry,rl in [(.14,.82,.035),(.39,.91,.028),(.56,.77,.042),(.81,.88,.030),(.94,.29,.038),(.24,.31,.025),(.68,.53,.033),(.49,.22,.027)]:
                Line(points=[x+w*rx,y+h*ry,x+w*(rx-.006),y+h*(ry-rl)],width=.55)

            # Player marker: compact figure without the surrounding circle.
            px=x+w*self.player_x; py=y+h*self.player_y
            Color(.012,.015,.02,.85)
            Ellipse(pos=(px-w*.022,py-h*.025),size=(w*.044,h*.020))
            Color(.56,.60,.63,1)
            Ellipse(pos=(px-w*.014,py-h*.014),size=(w*.028,h*.028))
            Color(.10,.13,.16,1)
            Ellipse(pos=(px-w*.009,py-h*.009),size=(w*.018,h*.018))
            Color(.38,.20,.16,1)
            Rectangle(pos=(px-w*.008,py-h*.016),size=(w*.016,h*.018))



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
        building=self.world.nearby_building()
        if building is not None:
            self.show_popup(f"Дом №{building}", "Ты внимательно осматриваешь здание.\\nПока ничего необычного не замечено.")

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
