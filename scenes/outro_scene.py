"""
Outro Scene — Closing with logo and tagline
Matches Remotion: OutroScene.tsx
Duration: ~20 seconds (600 frames at 30fps)
"""

from manim import *
from utils.colors import *
from utils.animations import *
import os


class OutroScene(Scene):
    """Closing scene with DRP logo and tagline"""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Gradient background
        bg = gradient_background()
        self.add(bg)
        
        # Load logo
        logo_path = os.path.join("assets", "DRP-logo.jpeg")
        if os.path.exists(logo_path):
            logo = ImageMobject(logo_path)
            logo.height = 3.0
            logo.move_to(UP * 0.8)
            logo.set_opacity(0)
            logo.scale(0.9)
            self.add(logo)
            
            self.play(
                logo.animate(rate_func=smooth, run_time=1.5)
                    .scale(1.0 / 0.9)
                    .set_opacity(1.0),
                Flash(logo, color=GOLD, flash_radius=2.0, run_time=1.5)
            )
        else:
            logo = Text("DRP", font_size=100, color=GOLD, weight="BOLD").move_to(UP * 0.8)
            self.play(GrowFromCenter(logo, run_time=1.5, rate_func=smooth))
        
        # Add glow
        logo_glow = logo.copy()
        logo_glow.set_stroke(color=GOLD, width=10, opacity=0.5)
        logo_glow.scale(1.15)
        self.add(logo_glow)
        self.play(
            logo_glow.animate(rate_func=there_and_back, run_time=2.0)
                .scale(1.2)
                .set_stroke(opacity=0.7)
        )
        self.wait(0.5)
        
        # Brand name
        brand_text = Text(
            "Decentralized Rights Protocol",
            font_size=36,
            color=EMERALD,
            weight="BOLD"
        ).next_to(logo, DOWN, buff=0.6)
        
        self.play(
            FadeIn(brand_text, shift=UP * 0.3, run_time=1.2, rate_func=smooth)
        )
        self.wait(0.5)
        
        # Tagline
        tagline = Text(
            "Recognizing contribution. Preserving dignity.",
            font_size=28,
            color=GOLD,
            weight="MEDIUM"
        ).next_to(brand_text, DOWN, buff=0.8)
        
        # Word-by-word reveal
        words = tagline.text.split()
        tagline_words = VGroup()
        for word in words:
            word_obj = Text(word, font_size=28, color=GOLD, weight="MEDIUM")
            tagline_words.add(word_obj)
        
        tagline_words.arrange(RIGHT, buff=0.15).move_to(tagline.get_center())
        
        self.play(
            LaggedStart(
                *[FadeIn(word, shift=UP * 0.2) for word in tagline_words],
                lag_ratio=0.2,
                run_time=2.5,
                rate_func=smooth
            )
        )
        self.wait(1.0)
        
        # Final emphasis (use Group so ImageMobject logo is allowed)
        all_content = Group(logo, logo_glow, brand_text, tagline_words)
        self.play(
            all_content.animate(rate_func=there_and_back, run_time=2.0).scale(1.05),
            Flash(logo, color=GOLD, flash_radius=2.5, run_time=2.0)
        )
        self.wait(2.0)
        
        # Exit
        all_elements = Group(all_content, bg)
        self.play(
            FadeOut(all_elements, shift=DOWN * 0.4, run_time=2.0, rate_func=smooth)
        )
        self.wait(0.5)
