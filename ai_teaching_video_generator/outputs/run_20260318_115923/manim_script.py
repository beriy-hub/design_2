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
        # scene: 电脑的记忆仓库
        # visual: 透明风格的电脑主机箱，内部组件可见，硬盘位置高亮显示
        # animation: 镜头推进至硬盘插槽，硬盘图标浮现并标注存储中心
        title_mob = Text('电脑的记忆仓库').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('电脑需要存放文件的地方，就像大脑需要记忆一样，这个部件叫做硬盘。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(0.83)

class Scene2(Scene):
    def construct(self):
        # scene: 传统机械硬盘的局限
        # visual: 机械硬盘内部剖面图，展示磁盘盘片和磁头臂
        # animation: 盘片高速旋转，磁头臂来回摆动，伴随机械运转的抖动效果
        title_mob = Text('传统机械硬盘的局限').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=8, y_length=4, tips=False)
        axes.next_to(title_mob, DOWN, buff=0.6)
        curve = axes.plot(lambda x: 0.1 * (x ** 2), color=YELLOW)
        self.play(Create(axes))
        self.play(Create(curve))
        caption_mob = Paragraph('以前的机械硬盘像唱片机，靠磁盘旋转读写，速度慢还怕震动。', alignment="center").scale(0.5).to_edge(DOWN)
        self.play(FadeIn(caption_mob, shift=UP))
        self.wait(1)
        self.wait(1.33)

class Scene3(Scene):
    def construct(self):
        # scene: 固态硬盘的核心结构
        # visual: 固态硬盘电路板特写，黑色存储芯片整齐排列
        # animation: 电流光效在芯片间快速穿梭，无机械运动，整体静止稳定
        title_mob = Text('固态硬盘的核心结构').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('固态硬盘没有机械部件，全靠电子芯片存储数据，结构更简单。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(1.33)

class Scene4(Scene):
    def construct(self):
        # scene: 速度的巨大飞跃
        # visual: 左右分屏对比，左边机械硬盘进度条，右边固态硬盘进度条
        # animation: 右边进度条瞬间满格，左边进度条缓慢爬行，显示时间差
        title_mob = Text('速度的巨大飞跃').scale(0.9).to_edge(UP)
        self.play(Write(title_mob))

        left_box = RoundedRectangle(corner_radius=0.2, width=5.2, height=2.8).set_stroke(GREEN_C, 2)
        right_box = RoundedRectangle(corner_radius=0.2, width=5.2, height=2.8).set_stroke(RED_C, 2)
        left_box.to_edge(LEFT).shift(DOWN * 0.2)
        right_box.to_edge(RIGHT).shift(DOWN * 0.2)

        left_head = Text('对比 A').scale(0.6).next_to(left_box, UP, buff=0.2)
        right_head = Text('对比 B').scale(0.6).next_to(right_box, UP, buff=0.2)

        left_text = Paragraph('读写速度提升巨大，开机和打开软件只需几秒钟，不再等待。', alignment="left").scale(0.45).move_to(left_box)
        right_text = Paragraph('要点 B', alignment="left").scale(0.45).move_to(right_box)

        self.play(FadeIn(left_box), FadeIn(right_box))
        self.play(Write(left_head), Write(right_head))
        self.play(FadeIn(left_text, shift=UP), FadeIn(right_text, shift=UP))
        self.wait(1)
        self.wait(1.00)

class Scene5(Scene):
    def construct(self):
        # scene: 耐用与静音
        # visual: 两个硬盘模型置于震动平台上，旁边分贝仪显示数值
        # animation: 机械硬盘模型剧烈晃动且分贝仪升高，固态硬盘模型静止且分贝仪低
        title_mob = Text('耐用与静音').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('没有噪音，不怕轻微震动，更省电，让电脑更安静可靠。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
        self.wait(1)
        self.wait(1.00)

class Scene6(Scene):
    def construct(self):
        # scene: 生活类比帮助记忆
        # visual: 左侧卡通管理员在巨大书架间奔跑，右侧手持发光平板轻松一点
        # animation: 管理员气喘吁吁递书，平板瞬间弹出书本图标，形成鲜明对比
        title_mob = Text('生活类比帮助记忆').scale(0.9).to_edge(UP)
        caption_mob = Paragraph('机械硬盘像跑着找书的图书管理员，固态硬盘像随手变出书的魔法平板。', alignment="center").scale(0.55).next_to(title_mob, DOWN, buff=0.6)
        self.play(Write(title_mob))
        self.play(FadeIn(caption_mob, shift=DOWN))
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
