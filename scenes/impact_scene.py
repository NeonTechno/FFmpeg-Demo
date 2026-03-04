"""
Impact Scene — Vision and benefits
Matches Remotion: ImpactScene.tsx
Duration: ~40 seconds (1200 frames at 30fps)
"""

from manim import *
from utils.colors import *
from utils.animations import *


class ImpactScene(Scene):
    """Impact & Vision: What DRP enables"""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Gradient background
        bg = gradient_background()
        self.add(bg)
        
        # Title
        title = Text(
            "Impact & Vision",
            font_size=48,
            color=EMERALD,
            weight="BOLD"
        ).to_edge(UP, buff=1.2)
        
        title_with_glow = glow_text_effect(title, intensity=0.8, color=EMERALD)
        self.play(entrance_fade(title_with_glow, shift=UP * 0.4, run_time=1.5))
        self.wait(0.5)
        
        # Impact items
        impacts = [
            ("🛡️", "Protect human rights data with quantum-safe security."),
            ("💎", "Realign incentives around verified, real-world contributions."),
            ("🤝", "Support marginalized communities and human-rights defenders."),
            ("🌐", "Accelerate UN Sustainable Development Goals through transparent governance."),
        ]
        
        impact_cards = VGroup()
        for icon, text in impacts:
            card = RoundedRectangle(
                width=9.0,
                height=2.2,
                corner_radius=0.3,
                fill_color=PANEL_BG,
                fill_opacity=0.8,
                stroke_color=EMERALD,
                stroke_width=2.5
            )
            
            icon_text = Text(icon, font_size=44)
            text_obj = Text(
                text,
                font_size=24,
                color=CLEAN_WHITE,
                weight="MEDIUM"
            )
            
            content = VGroup(icon_text, text_obj).arrange(RIGHT, buff=0.5)
            content.move_to(card.get_center())
            
            card_group = VGroup(card, content)
            impact_cards.add(card_group)
        
        # Arrange horizontally (will scroll)
        impact_cards.arrange(RIGHT, buff=1.0).move_to(DOWN * 0.3)
        
        # Animate each impact card
        for i, card_group in enumerate(impact_cards):
            card_group.shift(LEFT * 12)  # Start off-screen
            self.add(card_group)
            
            # Slide in
            self.play(
                card_group.animate(rate_func=smooth, run_time=2.0).shift(RIGHT * 12)
            )
            self.wait(2.5)
            
            # Emphasis animation
            self.play(
                card_group.animate(rate_func=there_and_back, run_time=1.0).scale(1.08),
                Flash(card_group[0], color=EMERALD, flash_radius=0.8, run_time=1.0)
            )
            self.wait(1.0)
            
            # Slide out
            if i < len(impact_cards) - 1:
                self.play(
                    card_group.animate(rate_func=smooth, run_time=1.5).shift(LEFT * 12)
                )
        
        # Show all together briefly
        if len(impact_cards) > 1:
            impact_cards.arrange(RIGHT, buff=0.5).move_to(DOWN * 0.3)
            self.play(
                *[card.animate(rate_func=smooth, run_time=1.5).move_to(
                    impact_cards.arrange(RIGHT, buff=0.5).move_to(DOWN * 0.3)[i].get_center()
                ) for i, card in enumerate(impact_cards)]
            )
            self.wait(2.0)
        
        # Exit
        all_elements = VGroup(title, impact_cards, bg)
        self.play(
            FadeOut(all_elements, shift=DOWN * 0.3, run_time=1.2, rate_func=smooth)
        )
        self.wait(0.3)
