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
        # scene: 引入概念
        # visual: 深蓝色科技背景，中央悬浮一颗发光的 CPU 芯片，周围漂浮着零散的程序图标
        # animation: CPU 芯片脉冲发光，程序图标被吸附过来，分裂成两组文字标签
        title_mob = Text('引入概念').scale(0.9).to_edge(UP)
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

        caption_mob = Paragraph('电脑运行程序时，离不开两个核心概念，进程和线程。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(0.83)

class Scene2(Scene):
    def construct(self):
        # scene: 什么是进程
        # visual: 屏幕中央出现一个独立的封闭盒子，盒子上写着进程二字，周围环绕内存条和文件图标
        # animation: 盒子贴上标签，周围资源图标通过光线连接到盒子上，表示资源分配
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

        caption_mob = Paragraph('进程是资源分配的最小单位，就像一个独立的包装盒。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.33)

class Scene3(Scene):
    def construct(self):
        # scene: 什么是线程
        # visual: 镜头推进到盒子内部，看到多条流动的光线在盒子里穿梭
        # animation: 光线在盒子内快速移动，代表执行路径，光线末端有小箭头指示方向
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

        caption_mob = Paragraph('线程是 CPU 调度的最小单位，是进程里的实际执行者。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.33)

class Scene4(Scene):
    def construct(self):
        # scene: 资源归属区别
        # visual: 分屏画面，左边一个独立盒子，右边盒子里站着三个小人
        # animation: 左边盒子独占外部资源，右边三个小人共享盒内的同一份工具
        title_mob = Text('资源归属区别').scale(0.9).to_edge(UP)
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

        caption_mob = Paragraph('进程独占资源，而同一进程内的线程共享资源。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.67)

class Scene5(Scene):
    def construct(self):
        # scene: 稳定性区别
        # visual: 画面中有两个独立的盒子，其中一个盒子内部的一根光线突然断裂变红
        # animation: 断裂光线的盒子整体闪烁后消失，另一个盒子保持正常运作
        title_mob = Text('稳定性区别').scale(0.9).to_edge(UP)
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

        caption_mob = Paragraph('一个进程崩溃不影响其他进程，但线程崩溃可能导致整个进程结束。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.67)

class Scene6(Scene):
    def construct(self):
        # scene: 生活类比总结
        # visual: 卡通餐厅厨房场景，厨房房间代表进程，里面的厨师代表线程
        # animation: 厨房建筑静止不动，多位厨师在厨房内忙碌炒菜，共享灶台
        title_mob = Text('生活类比总结').scale(0.9).to_edge(UP)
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

        caption_mob = Paragraph('记住，进程好比厨房，线程好比厨师，厨房容纳厨师共同工作。', alignment="center").scale(0.5).to_edge(DOWN)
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
