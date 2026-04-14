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
        # scene: 进程与 CPU 的调度
        # visual: 屏幕中央是一个蓝色的 CPU 芯片图标。周围漂浮着多个不同颜色的矩形方块，每个方块上写着程序名称，代表进程。
        # animation: CPU 芯片闪烁光芒，依次抓取方块进入核心区域处理，处理完后弹出。多个方块在等待区排队。
        title_mob = Text('进程与 CPU 的调度').scale(0.9).to_edge(UP)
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

        caption_mob = Paragraph('进程就是正在运行的程序。CPU 是核心处理器，它负责调度这些进程。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(2.50)

class Scene2(Scene):
    def construct(self):
        # scene: 进程内部的线程
        # visual: 镜头推进到其中一个绿色进程方块内部。方块内出现多条流动的光带，每条光带颜色略有不同，代表线程。
        # animation: 光带在方块内部独立流动，有的快有的慢，但不出方块边界。光带之间偶尔有交汇点。
        title_mob = Text('进程内部的线程').scale(0.9).to_edge(UP)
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

        caption_mob = Paragraph('一个进程可以包含多个线程。线程是 CPU 调度的最小单位，它们在进程内并发执行。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(3.00)

class Scene3(Scene):
    def construct(self):
        # scene: 生活类比与区别
        # visual: 画面左侧是一座工厂大楼，代表进程。右侧是几个小人在忙碌，代表线程。工厂之间有围墙隔离。
        # animation: 工厂大楼独立矗立，小人在大楼内协作搬运货物。不同工厂的小人互不干扰，但同工厂小人共享工具。
        title_mob = Text('生活类比与区别').scale(0.9).to_edge(UP)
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

        caption_mob = Paragraph('进程好比工厂，线程好比车间里的工人。工厂之间独立，工人共享工厂资源。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(3.00)

ALL_SCENES = [
    Scene1,
    Scene2,
    Scene3
]
