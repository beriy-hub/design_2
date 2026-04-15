from manim import *

class Scene1(Scene):
    def construct(self):
        self.camera.background_color = "#0a192f"
        grid = NumberPlane(
            x_range=[-8, 8], y_range=[-5, 5],
            background_line_style={"stroke_color": BLUE_E, "stroke_opacity": 0.3}
        )
        self.play(FadeIn(grid), run_time=1)

        icon_bg = Square(side_length=1.2, fill_color=GRAY, fill_opacity=0.8)
        icon_txt = Text("TXT", font_size=24, color=WHITE)
        icon = VGroup(icon_bg, icon_txt)
        icon.move_to(ORIGIN)
        self.play(Write(icon), run_time=1)

        self.play(icon.animate.scale(1.8), run_time=0.5)

        workshop = Rectangle(width=5, height=3.5, stroke_color=BLUE, stroke_width=4, fill_opacity=0.1, fill_color=BLUE_D)
        self.play(ReplacementTransform(icon, workshop), run_time=1)

        mem = Rectangle(width=1.5, height=1, fill_color=GREEN, fill_opacity=0.4, stroke_width=0).move_to(workshop.get_left() + RIGHT*1.5)
        cpu = Rectangle(width=1.5, height=1, fill_color=YELLOW, fill_opacity=0.4, stroke_width=0).move_to(workshop.get_center())
        file = Rectangle(width=1.5, height=1, fill_color=RED, fill_opacity=0.4, stroke_width=0).move_to(workshop.get_right() + LEFT*1.5)
        zones = VGroup(mem, cpu, file)
        self.play(FadeIn(zones), run_time=1.5)

        mem_lbl = Text("内存", font_size=18, color=WHITE).next_to(mem, UP)
        cpu_lbl = Text("CPU", font_size=18, color=WHITE).next_to(cpu, UP)
        file_lbl = Text("文件", font_size=18, color=WHITE).next_to(file, UP)
        self.play(Write(VGroup(mem_lbl, cpu_lbl, file_lbl)), run_time=1)

        title = Text("进程 (Process)", font_size=36, color=WHITE).next_to(workshop, UP, buff=0.5)
        self.play(Write(title), run_time=1.5)
        self.wait(2)

class Scene2(Scene):
    def construct(self):
        self.camera.background_color = "#0a192f"
        workshop = Rectangle(width=5, height=3.5, stroke_color=BLUE, stroke_width=4, fill_opacity=0.1, fill_color=BLUE_D)
        self.play(Create(workshop), run_time=1)

        pool = Circle(radius=0.6, fill_color=TEAL, fill_opacity=0.5, stroke_width=2)
        pool.move_to(workshop.get_center())
        pool_lbl = Text("共享资源池", font_size=16, color=WHITE).next_to(pool, DOWN, buff=0.2)
        self.play(FadeIn(pool), Write(pool_lbl), run_time=1)

        p1 = Line(start=workshop.get_left()+RIGHT*0.5, end=workshop.get_right()+LEFT*0.5).shift(UP*0.8)
        p2 = Line(start=workshop.get_left()+RIGHT*0.5, end=workshop.get_right()+LEFT*0.5).shift(DOWN*0.8)
        p3 = Line(start=workshop.get_left()+RIGHT*0.5, end=workshop.get_right()+LEFT*0.5)
        paths = VGroup(p1, p2, p3)
        self.play(Create(paths), run_time=1)

        w1 = Circle(radius=0.2, fill_color=YELLOW, fill_opacity=0.9).move_to(p1.get_start())
        w2 = Circle(radius=0.2, fill_color=ORANGE, fill_opacity=0.9).move_to(p2.get_start())
        w3 = Circle(radius=0.2, fill_color=GREEN, fill_opacity=0.9).move_to(p3.get_start())
        workers = VGroup(w1, w2, w3)
        self.play(FadeIn(workers), run_time=0.5)

        self.play(
            MoveAlongPath(w1, p1),
            MoveAlongPath(w2, p2),
            MoveAlongPath(w3, p3),
            run_time=3
        )

        l1 = Text("线程1", font_size=16, color=YELLOW).next_to(w1, UP, buff=0.1)
        l2 = Text("线程2", font_size=16, color=ORANGE).next_to(w2, UP, buff=0.1)
        l3 = Text("线程3", font_size=16, color=GREEN).next_to(w3, UP, buff=0.1)
        labels = VGroup(l1, l2, l3)
        self.play(Write(labels), run_time=1.5)

        narr = Text("共享资源，独立执行", font_size=20, color=WHITE).to_edge(DOWN)
        self.play(Write(narr), run_time=1)
        self.wait(2)

class Scene3(Scene):
    def construct(self):
        self.camera.background_color = "#0a192f"
        rect_a = Rectangle(width=2.5, height=2, stroke_color=BLUE, stroke_width=3, fill_opacity=0.2, fill_color=BLUE_D).shift(LEFT*3.5)
        rect_b = Rectangle(width=2.5, height=2, stroke_color=BLUE, stroke_width=3, fill_opacity=0.2, fill_color=BLUE_D).shift(LEFT*3.5 + DOWN*2.5)
        wall = Rectangle(width=0.2, height=5, fill_color=GRAY, fill_opacity=0.5, stroke_width=0).move_to(LEFT*3.5)
        left_grp = VGroup(rect_a, rect_b, wall)
        lbl_a = Text("进程A", font_size=20, color=WHITE).next_to(rect_a, UP)
        lbl_b = Text("进程B", font_size=20, color=WHITE).next_to(rect_b, DOWN)

        right_workshop = Rectangle(width=3, height=3, stroke_color=TEAL, stroke_width=3, fill_opacity=0.2, fill_color=TEAL_D).shift(RIGHT*3)
        pool = Circle(radius=0.5, fill_color=WHITE, fill_opacity=0.3).move_to(right_workshop.get_center())
        w1 = Dot(color=YELLOW).move_to(right_workshop.get_left() + RIGHT*0.5)
        w2 = Dot(color=ORANGE).move_to(right_workshop.get_center() + UP*0.5)
        w3 = Dot(color=GREEN).move_to(right_workshop.get_right() + LEFT*0.5)
        right_grp = VGroup(right_workshop, pool, w1, w2, w3)
        lbl_r = Text("进程C", font_size=20, color=WHITE).next_to(right_workshop, UP)

        self.play(Create(left_grp), Write(lbl_a), Write(lbl_b), run_time=2)
        self.play(Create(right_grp), Write(lbl_r), run_time=2)

        self.play(Indicate(rect_a), Indicate(rect_b), run_time=1.5)

        self.play(w3.animate.set_color(RED).scale(1.5), run_time=1)
        self.play(w1.animate.set_opacity(0.3), w2.animate.set_opacity(0.3), run_time=1)

        comp_text = Text(
            "进程：资源分配单位，独立安全\n线程：执行调度单位，轻量共享",
            font_size=22, color=WHITE, line_spacing=1.2
        ).to_edge(DOWN)
        self.play(Write(comp_text), run_time=2)
        self.wait(3)

class Scene4(Scene):
    def construct(self):
        self.camera.background_color = "#0a192f"
        building = Polygon(
            [-2, -1.5], [2, -1.5], [2, 1], [0, 2], [-2, 1],
            fill_color=ORANGE, fill_opacity=0.3, stroke_color=WHITE, stroke_width=2
        )
        roof = Polygon([0, 2], [-2.5, 1], [2.5, 1], fill_color=RED, fill_opacity=0.5, stroke_width=0)
        restaurant = VGroup(building, roof).scale(1.5)
        self.play(Create(restaurant), run_time=1.5)

        warehouse = Rectangle(width=1, height=1, fill_color=GRAY, fill_opacity=0.5, stroke_width=0).next_to(restaurant, LEFT, buff=0.5)
        meter = Circle(radius=0.3, fill_color=YELLOW, fill_opacity=0.6, stroke_width=0).next_to(restaurant, RIGHT, buff=0.5)
        self.play(FadeIn(warehouse), FadeIn(meter), run_time=1)

        c1 = Circle(radius=0.25, fill_color=WHITE, fill_opacity=0.8).move_to(building.get_center() + LEFT*0.8 + UP*0.3)
        c2 = Circle(radius=0.25, fill_color=WHITE, fill_opacity=0.8).move_to(building.get_center() + RIGHT*0.8 + UP*0.3)
        c3 = Circle(radius=0.25, fill_color=WHITE, fill_opacity=0.8).move_to(building.get_center() + DOWN*0.5)
        chefs = VGroup(c1, c2, c3)
        self.play(FadeIn(chefs), run_time=1)

        l1 = Text("切菜", font_size=14, color=BLACK).next_to(c1, UP, buff=0.1)
        l2 = Text("炒菜", font_size=14, color=BLACK).next_to(c2, UP, buff=0.1)
        l3 = Text("摆盘", font_size=14, color=BLACK).next_to(c3, DOWN, buff=0.1)
        self.play(Write(VGroup(l1, l2, l3)), run_time=1)

        card = Rectangle(width=4, height=1.5, fill_color=BLUE, fill_opacity=0.8, stroke_width=2)
        card_text = Text("进程 = 餐厅 (独立资源)\n线程 = 厨师 (分工协作)", font_size=20, color=WHITE, line_spacing=1.2)
        summary = VGroup(card, card_text).next_to(restaurant, RIGHT, buff=1)
        self.play(FadeIn(summary), run_time=1.5)

        self.play(
            FadeOut(building), FadeOut(roof), FadeOut(warehouse), FadeOut(meter),
            FadeOut(chefs), FadeOut(l1), FadeOut(l2), FadeOut(l3),
            run_time=2
        )
        self.play(summary.animate.move_to(ORIGIN).scale(1.2), run_time=1)
        self.wait(2)