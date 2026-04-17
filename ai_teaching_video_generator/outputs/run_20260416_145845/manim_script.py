from manim import *

class Scene1(Scene):
    def construct(self):
        process_box = RoundedRectangle(width=6, height=4, corner_radius=0.3, fill_color=BLUE_E, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2)
        process_text = Text("进程", font_size=28, color=WHITE).move_to(process_box.get_top() + UP*0.3)

        mem_rect = Rectangle(width=1.2, height=0.8, fill_color=GRAY, fill_opacity=0.9, stroke_color=WHITE)
        mem_text = Text("内存块", font_size=18, color=BLACK).move_to(mem_rect)
        mem_group = VGroup(mem_rect, mem_text)

        file_rect = Rectangle(width=1.2, height=0.8, fill_color=GRAY, fill_opacity=0.9, stroke_color=WHITE)
        file_text = Text("文件描述符", font_size=18, color=BLACK).move_to(file_rect)
        file_group = VGroup(file_rect, file_text)

        cpu_rect = Rectangle(width=1.2, height=0.8, fill_color=GRAY, fill_opacity=0.9, stroke_color=WHITE)
        cpu_text = Text("CPU配额", font_size=18, color=BLACK).move_to(cpu_rect)
        cpu_group = VGroup(cpu_rect, cpu_text)

        inner_group = VGroup(mem_group, file_group, cpu_group).arrange(DOWN, buff=0.4)
        inner_group.move_to(process_box)

        left_text = Text("独立地址空间", font_size=24, color=WHITE).next_to(process_box, LEFT, buff=1.0)

        right_box = RoundedRectangle(width=2.5, height=3.5, corner_radius=0.2, fill_opacity=0, stroke_color=WHITE, stroke_width=2)
        right_box.next_to(inner_group, RIGHT, buff=0.3)
        right_label = Text("资源集合", font_size=20, color=WHITE).next_to(right_box, UP, buff=0.2)
        right_vgroup = VGroup(right_box, right_label)

        self.play(FadeIn(process_box), Write(process_text), run_time=2)
        self.wait(0.5)

        self.play(Create(mem_group), run_time=1)
        self.play(Create(file_group), run_time=1)
        self.play(Create(cpu_group), run_time=1)
        self.play(Create(right_vgroup), FadeIn(left_text), run_time=2)
        self.wait(0.5)

        self.play(Indicate(process_box, color=YELLOW), run_time=1.5)
        self.play(FadeOut(VGroup(mem_group, file_group, cpu_group, right_vgroup, left_text)), run_time=2)
        self.wait(1)

class Scene2(Scene):
    def construct(self):
        process_outline = RoundedRectangle(width=6, height=4, corner_radius=0.3, fill_color=BLUE_E, fill_opacity=0.3, stroke_color=WHITE, stroke_width=2)
        proc_label = Text("进程", font_size=24, color=WHITE).next_to(process_outline, UP, buff=0.3)

        shared_mem = Rectangle(width=3, height=1.5, fill_color=GRAY, fill_opacity=0.8, stroke_color=WHITE)
        shared_text = Text("共享内存区", font_size=20, color=BLACK).move_to(shared_mem)
        shared_group = VGroup(shared_mem, shared_text)

        threads = []
        stacks = []
        lines = []
        for i in range(3):
            t = Circle(radius=0.4, fill_color=ORANGE, fill_opacity=0.9, stroke_color=WHITE)
            t.shift(LEFT * 1.5 + UP * (1 - i*1.2))
            threads.append(t)

            s = Square(side_length=0.3, fill_color=WHITE, fill_opacity=0.8, stroke_color=GRAY)
            s.next_to(t, LEFT, buff=0.3)
            stacks.append(s)

            l = Line(start=t.get_right(), end=shared_mem.get_left())
            lines.append(l)

        thread_group = VGroup(*threads)
        stack_group = VGroup(*stacks)
        line_group = VGroup(*lines)

        self.play(FadeIn(process_outline), Write(proc_label), run_time=2)
        self.wait(0.5)

        self.play(Create(thread_group), run_time=2)
        self.play(Create(stack_group), run_time=1.5)
        self.play(FadeIn(shared_group), run_time=1.5)

        self.play(Create(line_group), run_time=1.5)
        self.play(Indicate(threads[0], scale_factor=1.3, color=YELLOW), run_time=1.5)
        self.wait(0.5)

        self.play(Indicate(process_outline, color=TEAL), Indicate(shared_group, color=TEAL), run_time=1.5)
        self.wait(1)

class Scene3(Scene):
    def construct(self):
        left_proc = RoundedRectangle(width=2.5, height=3.5, corner_radius=0.2, fill_color=BLUE_E, fill_opacity=0.6, stroke_color=WHITE)
        left_threads = VGroup(*[Circle(radius=0.3, fill_color=ORANGE, fill_opacity=0.9, stroke_color=WHITE) for _ in range(3)])
        left_threads.arrange(DOWN, buff=0.4).move_to(left_proc)
        left_group = VGroup(left_proc, left_threads)
        left_group.shift(LEFT * 3.5)

        left_text = Text("轻量级切换", font_size=22, color=WHITE).next_to(left_group, DOWN, buff=0.5)

        right_procs = VGroup(*[RoundedRectangle(width=1.5, height=1.5, corner_radius=0.2, fill_color=BLUE_D, fill_opacity=0.6, stroke_color=WHITE) for _ in range(3)])
        right_procs.arrange(DOWN, buff=0.5).shift(RIGHT * 3.5)
        right_text = Text("重量级切换", font_size=22, color=WHITE).next_to(right_procs, DOWN, buff=0.5)

        arrow1 = Arrow(start=left_group.get_right(), end=right_procs.get_left(), buff=0.2, stroke_width=3, color=WHITE)
        arrow2 = Arrow(start=right_procs.get_left(), end=left_group.get_right(), buff=0.2, stroke_width=8, color=GRAY)

        top_para = Paragraph(
            "进程与线程是一对多的包含关系。\n"
            "线程切换开销远小于进程切换。\n"
            "合理设计协作是提升性能的关键。",
            font_size=20, color=WHITE, alignment="CENTER"
        )
        top_para.to_edge(UP, buff=0.5)

        self.play(FadeIn(left_group), FadeIn(left_text), FadeIn(right_procs), FadeIn(right_text), run_time=2.5)
        self.wait(0.5)

        self.play(Indicate(left_threads, color=GREEN), run_time=1.5)
        self.play(Indicate(right_procs, color=RED), run_time=2)

        self.play(GrowArrow(arrow1), GrowArrow(arrow2), run_time=1.5)

        right_faded = right_procs.copy().set_opacity(0.3)
        self.play(Transform(right_procs, right_faded), Indicate(left_group, color=YELLOW), FadeIn(top_para), run_time=2.5)
        self.wait(1)