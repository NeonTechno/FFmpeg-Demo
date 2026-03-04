"""
Solution Scene — Human-centered framework
Matches Remotion: SolutionScene.tsx
Duration: ~45 seconds (1350 frames at 30fps)
"""

from manim import *
from utils.colors import *
from utils.animations import *
import os


class SolutionScene(Scene):
    """Solution: DRP as human-centered framework"""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Gradient background
        bg = gradient_background()
        self.add(bg)
        
        # Flag image (if available)
        flag_path = os.path.join("assets", "Flag-for-the-world.jpeg")
        if os.path.exists(flag_path):
            flag = ImageMobject(flag_path)
            flag.height = 2.5
            flag.move_to(UP * 1.5)
            flag.set_opacity(0)
            flag.scale(0.9)
            self.add(flag)
            
            self.play(
                flag.animate(rate_func=smooth, run_time=1.5)
                    .scale(1.0 / 0.9)
                    .set_opacity(1.0),
                Flash(flag, color=EMERALD, flash_radius=1.5, run_time=1.5)
            )
            self.wait(0.5)
        else:
            flag = None
        
        # Title
        title = Text(
            "A human-centered framework for global impact",
            font_size=42,
            color=EMERALD,
            weight="BOLD"
        ).move_to(UP * 0.3)
        
        title_with_glow = glow_text_effect(title, intensity=0.8, color=EMERALD)
        self.play(
            FadeIn(title_with_glow, shift=UP * 0.4, run_time=1.5, rate_func=smooth)
        )
        self.wait(1.0)
        
        # Features with horizontal scroll effect
        features = [
            ("🔐", "Quantum-safe security with NIST-approved CRYSTALS-Kyber and CRYSTALS-Dilithium."),
            ("🤖", "AI-verified consensus using Proof of Status (PoST) and Proof of Activity (PoAT)."),
            ("⚡", "Sustainability-first incentives that reward clean energy and real-world impact."),
            ("🌍", "Human-rights-centered design that preserves dignity, privacy, and local context."),
        ]
        
        feature_cards = VGroup()
        for icon, text in features:
            card = RoundedRectangle(
                width=10.0,
                height=2.0,
                corner_radius=0.3,
                fill_color=PANEL_BG,
                fill_opacity=0.8,
                stroke_color=EMERALD,
                stroke_width=2.5
            )
            
            icon_text = Text(icon, font_size=40)
            text_obj = Text(
                text,
                font_size=22,
                color=CLEAN_WHITE,
                weight="MEDIUM"
            )
            
            content = VGroup(icon_text, text_obj).arrange(RIGHT, buff=0.5)
            content.move_to(card.get_center())
            
            card_group = VGroup(card, content)
            feature_cards.add(card_group)
        
        # Arrange horizontally (will scroll)
        feature_cards.arrange(RIGHT, buff=1.0).move_to(DOWN * 1.2)
        
        # Animate each feature card with icon rotation
        for i, card_group in enumerate(feature_cards):
            card_group.shift(LEFT * 12)  # Start off-screen
            self.add(card_group)
            
            # Slide in
            self.play(
                card_group.animate(rate_func=smooth, run_time=2.0).shift(RIGHT * 12),
                Rotate(card_group[1][0], angle=2*PI, run_time=2.0, rate_func=smooth)
            )
            self.wait(2.0)
            
            # Slide out
            self.play(
                card_group.animate(rate_func=smooth, run_time=1.5).shift(LEFT * 12)
            )
        
        # Exit
        elements = [bg, title]
        if flag:
            elements.append(flag)
        all_elements = VGroup(*elements)
        self.play(
            FadeOut(all_elements, shift=DOWN * 0.3, run_time=1.2, rate_func=smooth)
        )
        self.wait(0.3)
