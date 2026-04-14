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
        # scene: 进程：资源的容器
        # visual: 画面中央是一个发光的 CPU 芯片图标，周围环绕着多个不同颜色的立体方块，每个方块上写着程序名称如浏览器、音乐播放器。
        # animation: CPU 芯片发出脉冲光，彩色方块轮流向 CPU 移动并高亮，表示被调度执行，其他方块静止等待。
        title_mob = Text('进程：资源的容器').scale(0.9).to_edge(UP)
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

                caption_mob = Paragraph('想象 CPU 是大脑，进程就是正在运行的程序。它是系统分配资源的基本单位，拥有独立的内存空间。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)
        self.wait(2.50)

class Scene2(Scene):
    def construct(self):
        # scene: 线程：执行的最小单元
        # visual: 镜头快速推进到其中一个彩色方块内部，方块变为半透明，内部显示出多条流动的光线代表线程。
        # animation: 光线在方块内部并行穿梭，有的光线在计算，有的在等待，它们共享方块的边界和资源。
        title_mob = Text('线程：执行的最小单元').scale(0.9).to_edge(UP)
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

                caption_mob = Paragraph('进程里面还可以细分，这就是线程。线程是 CPU 调度的最小单位，同进程内的线程共享内存和资源。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)
        self.wait(2.50)

class Scene3(Scene):
    def construct(self):
        # scene: 生活类比：厨房与厨师
        # visual: 画面切换为卡通厨房场景，厨房的围墙代表进程，里面穿着不同颜色制服的厨师代表线程。
        # animation: 厨房门打开表示进程创建，多个厨师同时在灶台前炒菜、切菜，动作流畅并行。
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

                caption_mob = Paragraph('进程好比厨房，线程好比厨师。一个厨房可以有多个厨师同时做菜，共享厨具，效率更高。', alignment="center").scale(0.5).to_edge(DOWN)
                self.play(FadeIn(caption_mob, shift=UP))
                self.wait(1)
        self.wait(3.00)

ALL_SCENES = [
    Scene1,
    Scene2,
    Scene3
]
