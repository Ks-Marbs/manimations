from manim import *

class TransformCycle(Scene):
    def construct(self):
        numberplane = NumberPlane()
        numberplane.set_opacity(0.2)
        self.add(numberplane)

        #start
        t1 = Text("Welcome!").set_color(WHITE)
        t2 = Text("This is my first manim animation!").set_color(WHITE)
        t3 = Text("It's a small proof about dice").set_color(WHITE)
        t4 = Text("Enjoy!").set_color(WHITE)

        x = VGroup(t1, t2, t3, t4).arrange(direction=DOWN)

        self.play(Write(x[0]),run_time =1.2)
        self.wait(0.3)
        self.play(Write(x[1]),run_time =1.7)
        self.wait(0.3)
        self.play(Write(x[2]),run_time =1.7)
        self.wait(0.3)
        self.play(Write(x[3]),run_time =1.2)
        self.wait(1.3)

        self.play(LaggedStart(x[0].animate.shift(20*LEFT),x[1].animate.shift(20*RIGHT),x[2].animate.shift(20*LEFT),x[3].animate.shift(20*RIGHT),lag_ratio=0.15, run_time=2.0))
        self.wait(0.3)


        self.remove(x)
        #the rest


        text = Text("Which do you think is more likely?")
        text.scale(0.85)
        self.play(Write(text),run_time = 1.6)
        self.wait(0.4)
        self.play(text.animate.shift(3.5*UP))
        text2 = Text("A D4 lose to a D5")
        text2.scale(0.85).shift(2.5*UP)
        self.play(Write(text2),run_time = 1.6)
        text3 = Text("or")
        text3.scale(0.85).shift(0.35*UP)
        
        self.play(Write(text3),run_time = 0.3)
        text4 = Text("4 D4s lose to a D20?")
        text4.scale(0.85).shift(-0.5*UP)
        self.play(Write(text4),run_time = 1.3)


        die = RoundedRectangle(
                    corner_radius=0.2,
                    height=1.0,
                    width=1.0,
                    stroke_color=WHITE,
                    fill_color=TEAL,
                    fill_opacity=1.0,
                )
        self.wait()

        for t in [die]:
            self.play(Transform(text,t), run_time=1.5)
            self.wait(0.5)



# Opposites:
# self.add(), self.remove()
# self.play(FadeIn()) self.play(FadeOut())
# self.play(Write()) self.play(Unwrite())