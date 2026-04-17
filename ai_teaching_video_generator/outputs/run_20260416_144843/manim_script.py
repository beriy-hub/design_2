from manim import *

class Scene1(Scene):
    def construct(self):
        proc_box = RoundedRectangle(width=4, height=3, corner_radius=0.3, fill_color=BLUE, fill_opacity=0.2, stroke_color=BLUE, stroke_width=3)
        proc_box.to_edge(UP, buff=1.5)

        mem_rect = Rectangle(width=1.2, height=0.5, fill_color=GRAY, fill_opacity=0.5, stroke_color=WHITE)
        fd_rect = Rectangle(width=1.2, height=0.5, fill_color=GRAY, fill_opacity=0.5, stroke_color=WHITE)
        cpu_rect = Rectangle(width=1.2, height=0.5, fill_color=GRAY, fill_opacity=0.5, stroke_color=WHITE)
        mem_rect.move_to(proc_box.get_center() + UP*0.8)
        fd_rect.move_to(proc_box.get_center())
        cpu_rect.move_to(proc_box.get_center() + DOWN*0.8)

        proc_a = Circle(radius=0.6, fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE)
        proc_b = Circle(radius=0.6, fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE)
        proc_a.next_to(proc_box, LEFT, buff=1.5)
        proc_b.next_to(proc_box, RIGHT, buff=1.5)

        sep_line = Line(LEFT*3, RIGHT*3, color=GRAY, stroke_width=2)
        sep_line.move_to(ORIGIN)

        bottom_txt = Text("资源分配单位：进程", font_size=28, color=WHITE)
        bottom_txt.to_edge(DOWN, buff=1)

        self.play(FadeIn(proc_box))
        self.play(Create(VGroup(mem_rect, fd_rect, cpu_rect)))
        self.play(FadeIn(VGroup(proc_a, proc_b, sep_line)))
        self.play(Write(bottom_txt))
        self.play(Indicate(VGroup(proc_box, proc_a, proc_b)))
        self.wait(2)

class Scene2(Scene):
    def construct(self):
        proc_box = RoundedRectangle(width=4, height=3, corner_radius=0.3, fill_color=BLUE, fill_opacity=0.2, stroke_color=BLUE, stroke_width=3)
        proc_box.to_edge(UP, buff=1.5)

        t1 = Circle(radius=0.4, fill_color=TEAL, fill_opacity=0.6, stroke_color=TEAL)
        t2 = Circle(radius=0.4, fill_color=TEAL, fill_opacity=0.6, stroke_color=TEAL)
        t3 = Circle(radius=0.4, fill_color=TEAL, fill_opacity=0.6, stroke_color=TEAL)
        t1.move_to(proc_box.get_center() + UP*0.8)
        t2.move_to(proc_box.get_center())
        t3.move_to(proc_box.get_center() + DOWN*0.8)

        heap_rect = Rectangle(width=3, height=0.6, fill_color=GRAY, fill_opacity=0.4, stroke_color=WHITE)
        heap_rect.next_to(proc_box, DOWN, buff=0.5)

        arrow = Arrow(start=LEFT*1.5, end=RIGHT*1.5, color=RED, buff=0)
        arrow.next_to(proc_box, UP, buff=0.5)

        right_txt = Text("CPU调度基本单位", font_size=24, color=WHITE)
        right_txt.next_to(proc_box, RIGHT, buff=1.5)

        self.play(FadeIn(proc_box))
        self.play(Create(VGroup(t1, t2, t3)))
        self.play(Create(heap_rect), Indicate(heap_rect))
        self.play(GrowArrow(arrow))
        self.play(FadeIn(right_txt))
        self.play(Indicate(VGroup(t1, t2, t3)))
        self.wait(2)

class Scene3(Scene):
    def construct(self):
        left_box1 = RoundedRectangle(width=2, height=2, corner_radius=0.2, fill_color=BLUE, fill_opacity=0.2, stroke_color=BLUE)
        left_box2 = RoundedRectangle(width=2, height=2, corner_radius=0.2, fill_color=BLUE, fill_opacity=0.2, stroke_color=BLUE)
        left_box1.move_to(LEFT*3)
        left_box2.move_to(LEFT*1.5)

        l_circ = Circle(radius=0.4, fill_color=TEAL, fill_opacity=0.6, stroke_color=TEAL)
        l_circ.move_to(left_box2.get_center())
        l_circ_red = l_circ.copy().set_fill(RED, opacity=0.8).set_stroke(RED)

        right_box = RoundedRectangle(width=2.5, height=2.5, corner_radius=0.2, fill_color=BLUE, fill_opacity=0.2, stroke_color=BLUE)
        right_box.move_to(RIGHT*3)
        right_box_red = right_box.copy().set_stroke(RED, width=6)

        r_circ = Circle(radius=0.4, fill_color=TEAL, fill_opacity=0.6, stroke_color=TEAL)
        r_circ.move_to(right_box.get_center())
        r_circ_red = r_circ.copy().set_fill(RED, opacity=0.8).set_stroke(RED)

        txt1 = Text("进程隔离：崩溃不影响其他", font_size=20, color=WHITE)
        txt2 = Text("线程共享：异常导致进程终止", font_size=20, color=WHITE)
        txt_group = VGroup(txt1, txt2).arrange(DOWN, buff=0.5)
        txt_group.to_edge(DOWN, buff=1)

        self.play(FadeIn(VGroup(left_box1, left_box2, right_box)))
        self.play(FadeIn(VGroup(l_circ, r_circ)))
        self.play(Transform(l_circ, l_circ_red))
        self.play(FadeOut(l_circ))
        self.play(Transform(r_circ, r_circ_red))
        self.play(Transform(right_box, right_box_red))
        self.play(Write(txt1), Write(txt2))
        self.play(Create(Line(left_box2.get_right(), right_box.get_left(), color=GRAY)))
        self.play(FadeOut(VGroup(left_box1, left_box2, right_box, r_circ, txt_group)))
        self.wait(2)