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
        # scene: CPU 与进程的概念
        # visual: 深色科技背景，中央悬浮一个发光的 CPU 芯片图标。周围漂浮着三个不同颜色的立方体，分别标记为进程 A、进程 B、进程 C。
        # animation: CPU 芯片规律闪烁。三个进程立方体从四周飞入画面。CPU 发出一道光束连接进程 A，表示正在调度。

                title_mob = Text('CPU 与进程的概念').scale(0.9).to_edge(UP)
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

                caption_mob = Paragraph('电脑的核心是 CPU。正在运行的程序，就是一个进程。CPU 负责调度这些进程块，分配计算资源。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)

        self.wait(2.50)

class Scene2(Scene):
    def construct(self):
        # scene: 进程内的线程结构
        # visual: 镜头推进到进程 A 的内部。立方体变为半透明，内部显示出三条流动的光带，代表线程。
        # animation: 相机快速推近。进程内部的光带开始快速流动，展示并行处理的效果。光带之间互不干扰。

                title_mob = Text('进程内的线程结构').scale(0.9).to_edge(UP)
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

                caption_mob = Paragraph('进程内部还能细分。最小的执行单位叫做线程。一个进程里，可以有多条线程同时工作，提高效率。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)

        self.wait(2.50)

class Scene3(Scene):
    def construct(self):
        # scene: 生活类比：厨房与厨师
        # visual: 画面左侧保留抽象的进程线程图，右侧出现一个卡通厨房场景。厨房框线对应进程，里面的厨师对应线程。
        # animation: 右侧厨房中，三位厨师同时在不同灶台炒菜。左侧线程光带与右侧厨师动作同步闪烁，建立关联。

                title_mob = Text('生活类比：厨房与厨师').scale(0.9).to_edge(UP)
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

                caption_mob = Paragraph('举个例子：进程好比厨房，线程就是厨师。厨房提供空间，厨师真正干活。这样区分，就好记了。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)

        self.wait(3.00)

ALL_SCENES = [
    Scene1,
    Scene2,
    Scene3
]
