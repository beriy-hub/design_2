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
        # scene: 进程与 CPU 的关系
        # visual: 画面中央是一个蓝色的 CPU 芯片图标，周围漂浮着三个不同颜色的方块，分别标记为浏览器、音乐播放器、文本编辑器。
        # animation: CPU 芯片发出脉冲光，依次高亮周围的方块，表示正在调度处理。方块之间有虚线连接 CPU。
        title_mob = Text('进程与 CPU 的关系').scale(0.9).to_edge(UP)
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

                caption_mob = Paragraph('进程就是正在运行的程序。CPU 就像大脑，负责调度这些独立的任务包。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)
        self.wait(1.67)

class Scene2(Scene):
    def construct(self):
        # scene: 进程内的线程
        # visual: 镜头推进到浏览器进程方块内部，看到里面包含三个小圆点，标记为线程 1、线程 2、线程 3。
        # animation: 小圆点在方块内部独立移动，有的快有的慢，展示并发执行的状态。
        title_mob = Text('进程内的线程').scale(0.9).to_edge(UP)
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

                caption_mob = Paragraph('一个进程可以包含多个线程。线程是 CPU 调度的最小单位，它们共享进程的资源。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)
        self.wait(2.00)

class Scene3(Scene):
    def construct(self):
        # scene: 厨房类比记忆
        # visual: 画面切换为卡通厨房场景。整个厨房房间代表进程，里面有三位厨师代表线程。
        # animation: 厨房门关闭表示资源隔离，三位厨师在同一个厨房内各自炒菜，动作同步进行。
        title_mob = Text('厨房类比记忆').scale(0.9).to_edge(UP)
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

                caption_mob = Paragraph('进程好比厨房，线程好比厨师。一个厨房内，多个厨师可以同时做菜，效率更高。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)
        self.wait(2.50)

ALL_SCENES = [
    Scene1,
    Scene2,
    Scene3
]
