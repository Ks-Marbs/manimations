from manim import *

class TransformCycle(Scene):
    def construct(self):
        numberplane = NumberPlane()
        numberplane.set_opacity(0.2)
        self.add(numberplane)

        t = Circle()
        self.play(Write(t))

        text = Text('Welcome!').scale(1).shift(UP).shift(UP).shift(UP).shift(LEFT).shift(LEFT).shift(LEFT).shift(LEFT).shift(LEFT)
        self.play(Write(text),run_time =0.8)

        text1 = Text('This is my first manim animation').scale(1).shift(UP).shift(UP).shift(LEFT)
        self.play(Write(text1),run_time =1.5)

        text2 = Text('Enjoy!').scale(1).shift(UP).shift(LEFT).shift(LEFT).shift(LEFT).shift(LEFT)
        self.play(FadeIn(text2),run_time =0.8)

        
        self.wait()
        self.remove(text2)
        self.play(FadeOut(text1))
        for t in [text1,text2]:
            self.play(Transform(text,t), run_time=1.5)
            self.wait(0.5)


# Opposites:
# self.add(), self.remove()
# self.play(FadeIn()) self.play(FadeOut())
            