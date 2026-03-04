"""
Intro Scene — Opening hook with philosophical question
Matches Remotion: IntroScene.tsx
Duration: ~25 seconds (750 frames at 30fps)
"""

from manim import *
from utils.colors import *
from utils.animations import *


class IntroScene(Scene):
    """Opening scene: 'How does society measure value?'"""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Gradient background
        bg = gradient_background()
        self.add(bg)
        
        # Main question text
        title = Text(
            "How does society measure value?",
            font_size=56,
            color=CLEAN_WHITE,
            weight="BOLD"
        ).move_to(UP * 0.5)
        
        # Subtitle with DRP introduction
        subtitle = Text(
            "Introducing Decentralized Rights Protocol",
            font_size=32,
            color=EMERALD,
            weight="MEDIUM"
        ).next_to(title, DOWN, buff=0.6)
        
        # Word-by-word reveal for title
        self.play(
            *[Write(title[i:i+1], run_time=0.15) for i in range(len(title))],
            run_time=3.0,
            rate_func=smooth
        )
        self.wait(0.5)
        
        # Subtitle with glow effect
        subtitle_with_glow = glow_text_effect(subtitle, intensity=0.8)
        self.play(
            FadeIn(subtitle_with_glow, shift=UP * 0.3, run_time=1.5, rate_func=smooth)
        )
        self.wait(2.0)
        
        # Subtle zoom effect for emphasis
        self.play(
            title.animate(rate_func=smooth, run_time=2.0).scale(1.05),
            subtitle.animate(rate_func=smooth, run_time=2.0).scale(1.05)
        )
        self.wait(1.0)
        
        # Exit
        all_elements = VGroup(title, subtitle, bg)
        self.play(
            FadeOut(all_elements, shift=UP * 0.4, run_time=1.5, rate_func=smooth)
        )
        self.wait(0.3)
