"""
How It Works Scene — 3-layer architecture
Matches Remotion: HowItWorksScene.tsx
Duration: ~60 seconds (1800 frames at 30fps)
"""

from manim import *
from utils.colors import *
from utils.animations import *


class HowItWorksScene(Scene):
    """How DRP works: 3-layer system"""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Gradient background
        bg = gradient_background()
        self.add(bg)
        
        # Title
        title = Text(
            "How DRP Works",
            font_size=48,
            color=EMERALD,
            weight="BOLD"
        ).to_edge(UP, buff=1.2)
        
        title_with_glow = glow_text_effect(title, intensity=0.8, color=EMERALD)
        self.play(entrance_fade(title_with_glow, shift=UP * 0.4, run_time=1.5))
        self.wait(0.5)
        
        # Three layers
        layers = [
            {
                "title": "Contribution Layer",
                "desc": "User submits action",
                "icon": "📝",
                "color": EMERALD,
            },
            {
                "title": "Verification Layer",
                "desc": "AI + decentralized validation",
                "icon": "✅",
                "color": "#3b82f6",  # Blue
            },
            {
                "title": "Contextual Trust Model",
                "desc": "Reputation within specific domains",
                "icon": "⭐",
                "color": "#a855f7",  # Purple
            },
        ]
        
        layer_cards = VGroup()
        for layer in layers:
            card = RoundedRectangle(
                width=6.5,
                height=3.0,
                corner_radius=0.3,
                fill_color=PANEL_BG,
                fill_opacity=0.8,
                stroke_color=ManimColor(layer["color"]),
                stroke_width=2.5
            )
            
            icon_text = Text(layer["icon"], font_size=48)
            title_text = Text(
                layer["title"],
                font_size=24,
                color=ManimColor(layer["color"]),
                weight="BOLD"
            )
            desc_text = Text(
                layer["desc"],
                font_size=20,
                color=CLEAN_WHITE,
                weight="MEDIUM"
            )
            
            header = VGroup(icon_text, title_text).arrange(RIGHT, buff=0.4)
            content = VGroup(header, desc_text).arrange(DOWN, buff=0.5)
            content.move_to(card.get_center())
            
            card_group = VGroup(card, content)
            layer_cards.add(card_group)
        
        # Arrange horizontally
        layer_cards.arrange(RIGHT, buff=0.8).move_to(DOWN * 0.3)
        
        # Animate each layer with icon rotation
        for i, card_group in enumerate(layer_cards):
            card_group.shift(LEFT * 14)  # Start off-screen
            self.add(card_group)
            
            # Slide in with icon rotation
            self.play(
                card_group.animate(rate_func=smooth, run_time=2.5).shift(RIGHT * 14),
                Rotate(card_group[1][0][0], angle=2*PI, run_time=2.5, rate_func=smooth)
            )
            self.wait(2.5)
            
            # Slide out
            if i < len(layer_cards) - 1:
                self.play(
                    card_group.animate(rate_func=smooth, run_time=1.5).shift(LEFT * 14)
                )
        
        # Show all layers together briefly
        if len(layer_cards) > 1:
            # Bring all back to center
            layer_cards.arrange(RIGHT, buff=0.6).move_to(DOWN * 0.3)
            self.play(
                *[card.animate(rate_func=smooth, run_time=1.5).move_to(
                    layer_cards.arrange(RIGHT, buff=0.6).move_to(DOWN * 0.3)[i].get_center()
                ) for i, card in enumerate(layer_cards)]
            )
            self.wait(2.0)
        
        # Exit
        all_elements = VGroup(title, layer_cards, bg)
        self.play(
            FadeOut(all_elements, shift=DOWN * 0.3, run_time=1.2, rate_func=smooth)
        )
        self.wait(0.3)
