from manim import *

class Scene1(Scene):
    def construct(self):
        rect = Rectangle(width=7, height=4.5, color=GRAY_B, fill_color=BLUE_D, fill_opacity=0.3)
        rect.move_to(ORIGIN)

        title = Text("进程", font_size=48, color=WHITE)
        desc = Text("独立程序", font_size=28, color=GRAY_A)
        title_group = VGroup(title, desc).arrange(DOWN, buff=0.3)

        c1 = Circle(radius=0.6, color=ORANGE, fill_color=ORANGE, fill_opacity=0.2)
        t1 = Text("内存", font_size=20, color=WHITE)
        g1 = VGroup(c1, t1)

        c2 = Circle(radius=0.6, color=ORANGE, fill_color=ORANGE, fill_opacity=0.2)
        t2 = Text("CPU", font_size=20, color=WHITE)
        g2 = VGroup(c2, t2)

        c3 = Circle(radius=0.6, color=ORANGE, fill_color=ORANGE, fill_opacity=0.2)
        t3 = Text("文件", font_size=20, color=WHITE)
        g3 = VGroup(c3, t3)

        circles = VGroup(g1, g2, g3).arrange(RIGHT, buff=0.8)
        circles.move_to(rect.get_center())

        self.play(FadeIn(rect), run_time=1.5)
        self.wait(0.5)
        self.play(Write(title_group), run_time=1.5)
        self.wait(0.5)
        self.play(Create(circles), run_time=1.5)
        self.wait(0.5)
        self.play(Circumscribe(rect, color=ORANGE, time_width=0.5), run_time=2)
        self.wait(1)

class Scene2(Scene):
    def construct(self):
        rect = Rectangle(width=7, height=4.5, color=GRAY_B, fill_color=BLUE_D, fill_opacity=0.3)
        rect.move_to(ORIGIN)

        dots = [Dot(color=ORANGE, radius=0.15) for _ in range(4)]
        positions = [
            rect.get_center() + LEFT * 1.5 + UP * 1.5,
            rect.get_center() + RIGHT * 1.5 + UP * 1.5,
            rect.get_center() + RIGHT * 1.5 + DOWN * 1.5,
            rect.get_center() + LEFT * 1.5 + DOWN * 1.5
        ]
        for dot, pos in zip(dots, positions):
            dot.move_to(pos)

        lines = [Line(dot.get_center(), rect.get_center(), color=GRAY_A, stroke_width=2) for dot in dots]
        paths = [Circle(radius=1.5, color=WHITE, stroke_opacity=0.1).move_to(rect.get_center()) for _ in range(4)]
        thread_group = VGroup(*dots, *lines)

        self.play(FadeIn(rect), run_time=1)
        self.wait(0.5)
        self.play(Create(dots), run_time=1)
        self.wait(0.5)
        self.play(Create(lines), run_time=1)
        self.wait(0.5)
        self.play(*[MoveAlongPath(dot, path) for dot, path in zip(dots, paths)], run_time=3)
        self.wait(0.5)
        self.play(AnimationGroup(*[dot.animate.set_color(BLUE).set_opacity(0.8) for dot in dots], lag_ratio=0.2), run_time=1.5)
        self.wait(0.5)
        self.play(thread_group.animate.scale(1.1), run_time=1)
        self.wait(1)

class Scene3(Scene):
    def construct(self):
        rect1 = RoundedRectangle(width=2.5, height=3, corner_radius=0.2, color=BLUE, fill_color=BLUE_D, fill_opacity=0.3)
        rect2 = RoundedRectangle(width=2.5, height=3, corner_radius=0.2, color=ORANGE, fill_color=ORANGE_D, fill_opacity=0.3)
        rect1.move_to(LEFT * 3)
        rect2.move_to(RIGHT * 3)

        arrow = DoubleArrow(rect1.get_right(), rect2.get_left(), buff=0.2, color=RED, stroke_width=4)
        arrow_text = Text("隔离", font_size=20, color=RED).next_to(arrow, UP, buff=0.2)

        factory = Square(side_length=1.5, color=YELLOW, fill_color=YELLOW, fill_opacity=0.2)
        worker = Circle(radius=0.4, color=ORANGE, fill_color=ORANGE, fill_opacity=0.5)
        worker.move_to(factory.get_center())

        t_factory = Text("工厂", font_size=20, color=WHITE).next_to(factory, DOWN, buff=0.2)
        t_worker = Text("工人", font_size=18, color=WHITE).move_to(worker.get_center())

        analogy_vgroup = VGroup(factory, worker, t_factory, t_worker)
        analogy_vgroup.move_to(DOWN * 2.5)

        analogy_text = Text("类比记忆", font_size=32, color=WHITE)
        analogy_text.next_to(analogy_vgroup, DOWN, buff=0.5)

        self.play(Create(rect1), Create(rect2), run_time=1.5)
        self.wait(0.5)
        self.play(GrowArrow(arrow), Write(arrow_text), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(analogy_vgroup), Write(analogy_text), run_time=1.5)
        self.wait(0.5)
        self.play(analogy_vgroup.animate.scale(1.15), run_time=1.5)
        self.wait(0.5)
        self.play(Circumscribe(analogy_text, color=ORANGE, time_width=0.5), run_time=2)
        self.wait(1.5)