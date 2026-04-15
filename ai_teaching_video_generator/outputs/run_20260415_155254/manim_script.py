from manim import *

class Scene1(Scene):
    def construct(self):
        rect = Rectangle(width=4, height=3, color=BLUE, fill_opacity=0.1, stroke_width=3)
        sq1 = Square(side_length=0.6, color=GRAY, fill_opacity=0.6)
        sq2 = Square(side_length=0.6, color=GRAY, fill_opacity=0.6)
        sq3 = Square(side_length=0.6, color=GRAY, fill_opacity=0.6)
        text = Text("进程", color=BLUE, font_size=48)

        sq1.move_to(LEFT * 5)
        sq2.move_to(UP * 4)
        sq3.move_to(RIGHT * 5)
        text.move_to(RIGHT * 4)

        self.play(FadeIn(rect), run_time=2)
        self.play(FadeIn(sq1), sq1.animate.move_to(rect.get_center() + LEFT * 1.2), run_time=1.5)
        self.play(FadeIn(sq2), sq2.animate.move_to(rect.get_center()), run_time=1.5)
        self.play(FadeIn(sq3), sq3.animate.move_to(rect.get_center() + RIGHT * 1.2), run_time=1.5)
        self.play(FadeIn(text), run_time=1.5)
        self.play(Indicate(rect, color=YELLOW, scale_factor=1.05), run_time=2)
        self.wait(2)

class Scene2(Scene):
    def construct(self):
        rect = Rectangle(width=4, height=3, color=BLUE, fill_opacity=0.1, stroke_width=3)
        dot = Dot(color=GRAY, radius=0.1)
        c1 = Circle(radius=0.4, color=ORANGE, fill_opacity=0.6)
        c2 = Circle(radius=0.4, color=ORANGE, fill_opacity=0.6)
        c3 = Circle(radius=0.4, color=ORANGE, fill_opacity=0.6)
        text = Text("线程", color=ORANGE, font_size=48)

        c1.move_to(LEFT * 4)
        c2.move_to(UP * 4)
        c3.move_to(RIGHT * 4)
        text.move_to(RIGHT * 4)

        pos1 = rect.get_center() + LEFT * 1.2 + UP * 0.8
        pos2 = rect.get_center() + DOWN * 0.8
        pos3 = rect.get_center() + RIGHT * 1.2 + UP * 0.8

        self.play(FadeIn(rect), run_time=1)
        self.play(Create(c1), c1.animate.move_to(pos1), run_time=1.5)
        self.play(Create(c2), c2.animate.move_to(pos2), run_time=1.5)
        self.play(Create(c3), c3.animate.move_to(pos3), run_time=1.5)
        self.play(FadeIn(dot), run_time=0.5)

        line1 = Line(pos1, dot.get_center(), color=GRAY)
        line2 = Line(pos2, dot.get_center(), color=GRAY)
        line3 = Line(pos3, dot.get_center(), color=GRAY)
        self.play(Create(line1), run_time=0.8)
        self.play(Create(line2), run_time=0.8)
        self.play(Create(line3), run_time=0.8)

        circles = VGroup(c1, c2, c3)
        self.play(Indicate(circles, color=ORANGE, scale_factor=1.2), run_time=2)
        self.play(circles.animate.set_color(TEAL), run_time=1.5)
        self.play(FadeIn(text), run_time=1.5)
        self.wait(2)

class Scene3(Scene):
    def construct(self):
        rrect = RoundedRectangle(width=4, height=3, corner_radius=0.3, color=BLUE, fill_opacity=0.1, stroke_width=3)
        sq1 = Square(side_length=0.5, color=GRAY, fill_opacity=0.6)
        sq2 = Square(side_length=0.5, color=GRAY, fill_opacity=0.6)
        sq3 = Square(side_length=0.5, color=GRAY, fill_opacity=0.6)
        sq4 = Square(side_length=0.5, color=GRAY, fill_opacity=0.6)

        text1 = Text("进程等于车间", color=ORANGE, font_size=32)
        text2 = Text("线程等于工人", color=ORANGE, font_size=32)
        vg1 = VGroup(text1)
        vg2 = VGroup(text2)

        para = Paragraph("记住这个类比：进程就像一间生产车间，线程就是车间里的工人。车间提供场地和设备，工人负责具体操作。多开车间成本高，多招工人效率高。", color=GRAY, font_size=20, width=8)

        sq1.move_to(LEFT * 5)
        sq2.move_to(UP * 4)
        sq3.move_to(RIGHT * 5)
        sq4.move_to(DOWN * 4)
        vg1.move_to(UP * 3)
        vg2.move_to(DOWN * 3)
        para.move_to(DOWN * 3.5)

        self.play(FadeIn(rrect), run_time=2)
        self.play(FadeIn(sq1), sq1.animate.move_to(rrect.get_center() + LEFT * 1 + UP * 0.8), run_time=1)
        self.play(FadeIn(sq2), sq2.animate.move_to(rrect.get_center() + RIGHT * 1 + UP * 0.8), run_time=1)
        self.play(FadeIn(sq3), sq3.animate.move_to(rrect.get_center() + LEFT * 1 + DOWN * 0.8), run_time=1)
        self.play(FadeIn(sq4), sq4.animate.move_to(rrect.get_center() + RIGHT * 1 + DOWN * 0.8), run_time=1)

        self.play(FadeIn(vg1), vg1.animate.next_to(rrect, RIGHT, buff=1.5), run_time=1.5)
        self.play(FadeIn(vg2), vg2.animate.next_to(vg1, DOWN, buff=0.5), run_time=1.5)
        self.play(FadeIn(para), run_time=2)

        all_elements = VGroup(rrect, sq1, sq2, sq3, sq4, vg1, vg2, para)
        self.play(Indicate(all_elements, color=YELLOW, scale_factor=1.02), run_time=2)
        self.play(FadeOut(all_elements), run_time=2)
        self.wait(1)