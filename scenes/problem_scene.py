"""
Problem Scene — Current systems reward financial capital
Matches Remotion: ProblemScene.tsx
Duration: ~35 seconds (1050 frames at 30fps)
"""

from manim import *
from utils.colors import *
from utils.animations import *


class ProblemScene(Scene):
    """Problem statement: systems overlook meaningful contribution"""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Gradient background
        bg = gradient_background()
        self.add(bg)
        
        # Title
        title = Text(
            "Current systems reward financial capital",
            font_size=48,
            color=EMERALD,
            weight="BOLD"
        ).to_edge(UP, buff=1.2)
        
        title_with_glow = glow_text_effect(title, intensity=0.7, color=EMERALD)
        self.play(entrance_fade(title_with_glow, shift=UP * 0.4, run_time=1.5))
        self.wait(0.5)
        
        # Subtitle
        subtitle = Text(
            "While overlooking meaningful human contribution",
            font_size=28,
            color=MUTED_WHITE,
            weight="MEDIUM"
        ).next_to(title, DOWN, buff=0.6)
        
        self.play(
            FadeIn(subtitle, shift=UP * 0.3, run_time=1.2, rate_func=smooth)
        )
        self.wait(1.0)
        
        # Problem items with icons
        items = [
            ("👥", "Mentorship"),
            ("📚", "Learning effort"),
            ("🤝", "Community service"),
            ("🌱", "Sustainability actions"),
        ]
        
        item_cards = VGroup()
        for icon, label in items:
            card = RoundedRectangle(
                width=2.8,
                height=1.8,
                corner_radius=0.3,
                fill_color=PANEL_BG,
                fill_opacity=0.7,
                stroke_color=EMERALD,
                stroke_width=2
            )
            
            icon_text = Text(icon, font_size=48)
            label_text = Text(label, font_size=20, color=EMERALD, weight="MEDIUM")
            
            content = VGroup(icon_text, label_text).arrange(DOWN, buff=0.3)
            content.move_to(card.get_center())
            
            card_group = VGroup(card, content)
            item_cards.add(card_group)
        
        item_cards.arrange(RIGHT, buff=0.6).move_to(DOWN * 0.5)
        
        # Staggered entrance
        self.play(
            LaggedStart(
                *[FadeIn(card, shift=UP * 0.4) for card in item_cards],
                lag_ratio=0.2,
                run_time=2.5,
                rate_func=smooth
            )
        )
        self.wait(1.0)
        
        # Add glow pulses to each card
        for card in item_cards:
            self.play(
                card.animate(rate_func=there_and_back, run_time=1.0).scale(1.1),
                Flash(card[0], color=EMERALD, flash_radius=0.5, run_time=1.0),
                lag_ratio=0.15
            )
        self.wait(1.5)
        
        # Exit
        all_elements = VGroup(title, subtitle, item_cards, bg)
        self.play(
            FadeOut(all_elements, shift=DOWN * 0.3, run_time=1.2, rate_func=smooth)
        )
        self.wait(0.3)
