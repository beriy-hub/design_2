from __future__ import annotations

from manim import *

config.frame_rate = 30



PROJECT_TITLE = 'AI Teaching Video'


def _split_bullets(text: str) -> list[str]:
    # 仅用于将旁白简单拆分成要点
    text = (text or '').replace('；', '。').replace(';', '.')
    parts = [p.strip() for p in text.split('。') if p.strip()]
    return parts[:6]


class Scene1(Scene):
    def construct(self):
        # scene: 程序与进程
        # visual: 屏幕中央显示一个静态的文件图标，下方标注“代码”，背景为电脑桌面。
        # animation: 文件图标发光并浮起，变形为一个正在行走的机器人形象。
        title_mob = Text('程序与进程').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=8, y_length=4, tips=False)
        axes.next_to(title_mob, DOWN, buff=0.6)
        curve = axes.plot(lambda x: 0.1 * (x ** 2), color=YELLOW)
        self.play(Create(axes))
        self.play(Create(curve))
        caption_mob = Paragraph('程序只是静止的代码，当它被加载运行，就变成了进程。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(0.83)

class Scene2(Scene):
    def construct(self):
        # scene: 什么是进程
        # visual: 一个透明的立方体容器出现，容器上标注“进程”，内部有内存块和文件资源图标。
        # animation: 各种资源图标飞入容器内，容器盖子关闭，表示资源被独占。
        title_mob = Text('什么是进程').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))

        cpu = RoundedRectangle(corner_radius=0.2, width=2.6, height=1.2).set_stroke(WHITE, 2)
        cpu_label = Text("CPU").scale(0.6).move_to(cpu)
        cpu_group = VGroup(cpu, cpu_label).to_edge(LEFT).shift(DOWN * 0.2)

        proc_boxes = VGroup(*[
            RoundedRectangle(corner_radius=0.15, width=3.0, height=0.8).set_stroke(BLUE_C, 2)
            for _ in range(3)
        ])
        proc_labels = VGroup(*[Text(f"Process {i+1}").scale(0.45) for i in range(3)])
        for b, t in zip(proc_boxes, proc_labels):
            t.move_to(b)
        procs = VGroup(*[VGroup(b, t) for b, t in zip(proc_boxes, proc_labels)])
        procs.arrange(DOWN, buff=0.35).to_edge(RIGHT).shift(DOWN * 0.2)

        arrow = Arrow(cpu_group.get_right(), procs.get_left(), buff=0.2)
        self.play(FadeIn(cpu_group, shift=RIGHT))
        for p in procs:
            self.play(FadeIn(p, shift=LEFT), run_time=0.35)
        self.play(GrowArrow(arrow), run_time=0.5)

        caption_mob = Paragraph('进程是资源分配的最小单位，拥有独立的内存空间。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.33)

class Scene3(Scene):
    def construct(self):
        # scene: 什么是线程
        # visual: 镜头推进到进程容器内部，显示几条流动的光线代表执行路径。
        # animation: 光线在容器内部快速流动，模拟 CPU 指令的执行过程。
        title_mob = Text('什么是线程').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))

        cpu = RoundedRectangle(corner_radius=0.2, width=2.6, height=1.2).set_stroke(WHITE, 2)
        cpu_label = Text("CPU").scale(0.6).move_to(cpu)
        cpu_group = VGroup(cpu, cpu_label).to_edge(LEFT).shift(DOWN * 0.2)

        proc_boxes = VGroup(*[
            RoundedRectangle(corner_radius=0.15, width=3.0, height=0.8).set_stroke(BLUE_C, 2)
            for _ in range(3)
        ])
        proc_labels = VGroup(*[Text(f"Process {i+1}").scale(0.45) for i in range(3)])
        for b, t in zip(proc_boxes, proc_labels):
            t.move_to(b)
        procs = VGroup(*[VGroup(b, t) for b, t in zip(proc_boxes, proc_labels)])
        procs.arrange(DOWN, buff=0.35).to_edge(RIGHT).shift(DOWN * 0.2)

        arrow = Arrow(cpu_group.get_right(), procs.get_left(), buff=0.2)
        self.play(FadeIn(cpu_group, shift=RIGHT))
        for p in procs:
            self.play(FadeIn(p, shift=LEFT), run_time=0.35)
        self.play(GrowArrow(arrow), run_time=0.5)

        caption_mob = Paragraph('线程是 CPU 调度的最小单位，是进程里的实际执行路径。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.33)

class Scene4(Scene):
    def construct(self):
        # scene: 包含关系
        # visual: 画面显示一个大圆圈代表进程，内部包含三个不同颜色的小圆点代表线程。
        # animation: 小圆点在大圆圈内独立移动，但无法超出大圆圈边界。
        title_mob = Text('包含关系').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))

        cpu = RoundedRectangle(corner_radius=0.2, width=2.6, height=1.2).set_stroke(WHITE, 2)
        cpu_label = Text("CPU").scale(0.6).move_to(cpu)
        cpu_group = VGroup(cpu, cpu_label).to_edge(LEFT).shift(DOWN * 0.2)

        proc_boxes = VGroup(*[
            RoundedRectangle(corner_radius=0.15, width=3.0, height=0.8).set_stroke(BLUE_C, 2)
            for _ in range(3)
        ])
        proc_labels = VGroup(*[Text(f"Process {i+1}").scale(0.45) for i in range(3)])
        for b, t in zip(proc_boxes, proc_labels):
            t.move_to(b)
        procs = VGroup(*[VGroup(b, t) for b, t in zip(proc_boxes, proc_labels)])
        procs.arrange(DOWN, buff=0.35).to_edge(RIGHT).shift(DOWN * 0.2)

        arrow = Arrow(cpu_group.get_right(), procs.get_left(), buff=0.2)
        self.play(FadeIn(cpu_group, shift=RIGHT))
        for p in procs:
            self.play(FadeIn(p, shift=LEFT), run_time=0.35)
        self.play(GrowArrow(arrow), run_time=0.5)

        caption_mob = Paragraph('一个进程可以包含多个线程，它们共享进程的资源。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.00)

class Scene5(Scene):
    def construct(self):
        # scene: 核心区别
        # visual: 分屏画面。左侧是沉重的铁箱切换，右侧是轻盈的光线切换。
        # animation: 左侧切换缓慢且有震动感，右侧切换瞬间完成且流畅。
        title_mob = Text('核心区别').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('进程切换开销大，线程切换开销小，线程更加轻量级。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(1.33)

class Scene6(Scene):
    def construct(self):
        # scene: 生活类比
        # visual: 一个卡通厨房场景，厨房门上写“进程”，里面有多个厨师写“线程”。
        # animation: 厨师们在同一个厨房里使用共享的灶具，同时制作不同的菜肴。
        title_mob = Text('生活类比').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))

        cpu = RoundedRectangle(corner_radius=0.2, width=2.6, height=1.2).set_stroke(WHITE, 2)
        cpu_label = Text("CPU").scale(0.6).move_to(cpu)
        cpu_group = VGroup(cpu, cpu_label).to_edge(LEFT).shift(DOWN * 0.2)

        proc_boxes = VGroup(*[
            RoundedRectangle(corner_radius=0.15, width=3.0, height=0.8).set_stroke(BLUE_C, 2)
            for _ in range(3)
        ])
        proc_labels = VGroup(*[Text(f"Process {i+1}").scale(0.45) for i in range(3)])
        for b, t in zip(proc_boxes, proc_labels):
            t.move_to(b)
        procs = VGroup(*[VGroup(b, t) for b, t in zip(proc_boxes, proc_labels)])
        procs.arrange(DOWN, buff=0.35).to_edge(RIGHT).shift(DOWN * 0.2)

        arrow = Arrow(cpu_group.get_right(), procs.get_left(), buff=0.2)
        self.play(FadeIn(cpu_group, shift=RIGHT))
        for p in procs:
            self.play(FadeIn(p, shift=LEFT), run_time=0.35)
        self.play(GrowArrow(arrow), run_time=0.5)

        caption_mob = Paragraph('进程好比厨房，线程好比厨师，多个厨师共享一个厨房工作。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.67)

ALL_SCENES = [
    Scene1,
    Scene2,
    Scene3,
    Scene4,
    Scene5,
    Scene6
]
