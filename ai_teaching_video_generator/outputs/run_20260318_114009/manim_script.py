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
        # scene: 什么是硬盘
        # visual: 一台半透明的电脑主机模型，内部硬件清晰可见，背景为科技蓝网格。
        # animation: 镜头缓慢推进至主机内部，硬盘位置发出黄色高亮光芒，其他部件变暗。
        title_mob = Text('什么是硬盘').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('电脑里有个重要部件，叫做硬盘。它是存放你所有照片和文件的地方。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(0.83)

class Scene2(Scene):
    def construct(self):
        # scene: 机械硬盘原理
        # visual: 机械硬盘内部结构特写，可见银色磁盘和机械臂。
        # animation: 磁盘高速旋转，机械臂来回摆动读取数据，伴随机械震动效果。
        title_mob = Text('机械硬盘原理').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('传统的机械硬盘，内部有磁盘在高速旋转。就像老式的唱片机，靠机械臂读取数据。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(1.33)

class Scene3(Scene):
    def construct(self):
        # scene: 固态硬盘结构
        # visual: 固态硬盘电路板特写，可见黑色存储芯片颗粒。
        # animation: 电流光效在芯片之间快速流动，没有任何机械部件运动。
        title_mob = Text('固态硬盘结构').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('而固态硬盘，内部全是电子芯片。没有任何机械运动部件，结构非常简单。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(1.33)

class Scene4(Scene):
    def construct(self):
        # scene: 速度对比
        # visual: 左右分屏，左边是机械硬盘图标，右边是固态硬盘图标。
        # animation: 同时点击打开软件，右边进度条瞬间满格，左边缓慢加载。
        title_mob = Text('速度对比').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=8, y_length=4, tips=False)
        axes.next_to(title_mob, DOWN, buff=0.6)
        curve = axes.plot(lambda x: 0.1 * (x ** 2), color=YELLOW)
        self.play(Create(axes))
        self.play(Create(curve))
        caption_mob = Paragraph('正因为没有机械延迟，固态硬盘的速度特别快。开机和打开软件，几乎不用等待。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.00)

class Scene5(Scene):
    def construct(self):
        # scene: 类比：大仓库
        # visual: 一个巨大的仓库场景，货架排列密集，一个工人站在入口。
        # animation: 工人接到订单后，奔跑很长的距离去货架取货，满头大汗。
        title_mob = Text('类比：大仓库').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('我们可以打个比方。机械硬盘像是一个巨大的仓库。管理员需要跑很远的路去取货物。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(1.33)

class Scene6(Scene):
    def construct(self):
        # scene: 类比：魔法柜
        # visual: 一个充满科技感的魔法柜子，只有一个取物口。
        # animation: 用户打个响指，柜子直接传送物品到手中，伴随闪光特效。
        title_mob = Text('类比：魔法柜').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('固态硬盘则像是一个魔法传送柜。你只需要打个响指，货物瞬间出现在面前。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(1.33)

class Scene7(Scene):
    def construct(self):
        # scene: 升级建议
        # visual: 固态硬盘产品图，旁边出现绿色对勾和向上箭头。
        # animation: 对勾闪烁，箭头向上增长，表示性能提升。
        title_mob = Text('升级建议').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=8, y_length=4, tips=False)
        axes.next_to(title_mob, DOWN, buff=0.6)
        curve = axes.plot(lambda x: 0.1 * (x ** 2), color=YELLOW)
        self.play(Create(axes))
        self.play(Create(curve))
        caption_mob = Paragraph('所以，想让旧电脑变流畅，升级固态硬盘是最简单有效的方法。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(0.83)

ALL_SCENES = [
    Scene1,
    Scene2,
    Scene3,
    Scene4,
    Scene5,
    Scene6,
    Scene7
]
