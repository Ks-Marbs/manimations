from manim import *

class TransformCycle(Scene):
    def construct(self):
        
        numberplane = NumberPlane()
        numberplane.set_opacity(0.2)
        self.add(numberplane)
        self.play(Create(numberplane, run_time = 1, lag_ratio=0.1),)




#intro


        text = Text("Which do you think is more likely?")
        text.scale(0.95)
        self.play(Write(text),run_time = 1.6)
        self.wait(0.4)
        self.play(text.animate.shift(3.3*UP),run_time = 0.6)

        text2 = Text("A D4 losing to a D5")
        text2.scale(0.85).shift(2.5*UP)
        d4 = RegularPolygon(n=4,
                            stroke_color=WHITE,
                            fill_color=TEAL,
                            fill_opacity=1.0,
                            ).round_corners(radius=0.15).shift(UP).shift(LEFT*16.0).scale(1.2)

        d5 = RegularPolygon(n=5,
                            stroke_color=WHITE,
                            fill_color=TEAL,
                            fill_opacity=1.0,
                            ).round_corners(radius=0.15).shift(UP).shift(RIGHT*16.0).scale(1.2)

        d20 = RegularPolygon(n=17,
                            stroke_color=WHITE,
                            fill_color=TEAL,
                            fill_opacity=1.0,
                            ).round_corners(radius=0.15).shift(DOWN*2.0).shift(RIGHT*16.0).scale(1.2)

        d4c = RegularPolygon(n=4,stroke_color=WHITE,fill_color=TEAL,fill_opacity=1.0,).round_corners(radius=0.15).shift(2.8*DOWN).shift(LEFT*15.4).scale(0.6)
        d4b = RegularPolygon(n=4,stroke_color=WHITE,fill_color=TEAL,fill_opacity=1.0,).round_corners(radius=0.15).shift(1.5*DOWN).shift(LEFT*16.7).scale(0.6)
        d4a = RegularPolygon(n=4,stroke_color=WHITE,fill_color=TEAL,fill_opacity=1.0,).round_corners(radius=0.15).shift(2.8*DOWN).shift(LEFT*16.7).scale(0.6).rotate(PI/4)
        d4d = RegularPolygon(n=4,stroke_color=WHITE,fill_color=TEAL,fill_opacity=1.0,).round_corners(radius=0.15).shift(1.5*DOWN).shift(LEFT*15.4).scale(0.6).rotate(PI/4)
        y = VGroup(d4a,d4b,d4c,d4d)
        self.play(LaggedStart(Write(text2),d4.animate.shift(12*RIGHT),d5.animate.shift(12*LEFT),lag_ratio=0.15,run_time = 2.3))

        text3 = Text("or")
        text3.scale(0.85).shift(0.3*UP)
        self.play(Write(text3),run_time = 0.15)


        text4 = Text("4 D4s losing to a D20?")
        text4.scale(0.85).shift(-0.3*UP)
        self.play(LaggedStart(Write(text4),y[0].animate.shift(12*RIGHT),y[1].animate.shift(12*RIGHT),y[2].animate.shift(12*RIGHT),y[3].animate.shift(12*RIGHT),d20.animate.shift(12*LEFT),lag_ratio=0.15,run_time = 2.3))
        self.wait(0.2)
        text5 = Text("What if I told you they're both \n the same as a coin flip?").shift(UP)
        self.play(LaggedStart(FadeOut(y),FadeOut(text),FadeOut(text2),FadeOut(text3),FadeOut(text4),FadeOut(d4),FadeOut(d5),FadeOut(d20),Write(text5),lag_ratio=0.1,run_time = 2.0))
        self.wait(0.7)
        self.play(FadeOut(text5))
        self.remove(y,text,text2,text3,text4,text5,d4,d5,d20)
        self.wait(0.9)
        
        te = Tex(r"First, to ensure proper notation: \\ $_mD_n$ is the sum of rolling $m$ die, \\ each with $n$ sides, 1 to $n$.")
        te.shift(2.4*UP)
        te.scale(1.4)
        te2 = Tex(r"$\mathbb{P}$ stands for probability, \\ and we are proving two theorems today:")
        te2.scale(1.4)
        te2.shift(0.3*UP)
        self.play(Write(te),run_time = 4)
        self.wait(0.3)
        self.play(Write(te2),run_time = 4)

        te3 = Tex(r"$\forall x,y,k \in \mathbb{N}*, x<y:$ ")
        te3.scale(1.5)
        te3.shift(-1.1*UP)
        self.play(Write(te3),run_time = 5)
        self.wait(0.2)
        te4 = Tex(r"1. $\mathbb{P} (D_x < D_{x+1}) = 0.5$ ")
        te4.scale(1.5)
        te4.shift(-2.1*UP)
        self.play(Write(te4),run_time = 5)
        self.wait(0.2)
        te5 = Tex(r"2. $\mathbb{P} (D_x < D_y) = \mathbb{P} (_kD_x < D_{ky})$ ")
        te5.scale(1.5)
        te5.shift(-3.1*UP)
        self.play(Write(te5),run_time = 5)









# Opposites:
# self.add(), self.remove()
# self.play(FadeIn()) self.play(FadeOut())
# self.play(Write()) self.play(Unwrite())