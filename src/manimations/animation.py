from manim import *

class TransformCycle(Scene):
    def construct(self):
        numberplane = NumberPlane()
        numberplane.set_opacity(0.2)
        self.add(numberplane)


        #the rest


        text = Text("Which do you think is more likely?")
        text.scale(0.85)
        self.play(Write(text),run_time = 1.6)
        self.wait(0.4)
        self.play(text.animate.shift(3.2*UP))

        text2 = Text("A D4 lose to a D5")
        text2.scale(0.85).shift(2.5*UP)
        d4 = Triangle(
                    stroke_color=WHITE,
                    fill_color=TEAL,
                    fill_opacity=1.0,
                    ).round_corners(radius=0.15).shift(UP).shift(LEFT*16.0).scale(1.2)

        d4c = Triangle(stroke_color=WHITE,fill_color=TEAL,fill_opacity=1.0,).round_corners(radius=0.15).shift(2.6*DOWN).shift(LEFT*15.9).scale(0.6)
        d4b = Triangle(stroke_color=WHITE,fill_color=TEAL,fill_opacity=1.0,).round_corners(radius=0.15).shift(1.5*DOWN).shift(LEFT*16.8).scale(0.6)
        d4a = Triangle(stroke_color=WHITE,fill_color=TEAL,fill_opacity=1.0,).round_corners(radius=0.15).shift(2.6*DOWN).shift(LEFT*16.8).scale(0.6).rotate(PI)
        d4d = Triangle(stroke_color=WHITE,fill_color=TEAL,fill_opacity=1.0,).round_corners(radius=0.15).shift(1.5*DOWN).shift(LEFT*15.9).scale(0.6).rotate(PI)
        y = VGroup(d4a,d4b,d4c,d4d)
        self.play(LaggedStart(Write(text2),d4.animate.shift(12*RIGHT),lag_ratio=0.15,run_time = 1.6))

        text3 = Text("or")
        text3.scale(0.85).shift(0.3*UP)
        self.play(Write(text3),run_time = 0.2)


        text4 = Text("4 D4s lose to a D20?")
        text4.scale(0.85).shift(-0.3*UP)
        self.play(LaggedStart(Write(text4),y[0].animate.shift(12*RIGHT),y[1].animate.shift(12*RIGHT),y[2].animate.shift(12*RIGHT),y[3].animate.shift(12*RIGHT),lag_ratio=0.15,run_time = 1.6))








        squaredie = RoundedRectangle(
                    corner_radius=0.2,
                    height=1.0,
                    width=1.0,
                    stroke_color=WHITE,
                    fill_color=TEAL,
                    fill_opacity=1.0,
                )
        self.wait()

        for t in [d4]:
            self.play(Transform(text,t), run_time=1.5)
            self.wait(0.5)



# Opposites:
# self.add(), self.remove()
# self.play(FadeIn()) self.play(FadeOut())
# self.play(Write()) self.play(Unwrite())