"""
Logo Scene — DRP logo reveal
Matches Remotion: LogoScene.tsx
Duration: ~15 seconds (450 frames at 30fps)
"""

from manim import *
from utils.colors import *
from utils.animations import *
import os


class LogoScene(Scene):
    """Logo reveal with DRP branding"""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Gradient background
        bg = gradient_background()
        self.add(bg)
        
        # Load logo image
        logo_path = os.path.join("assets", "DRP-logo.jpeg")
        if os.path.exists(logo_path):
            logo = ImageMobject(logo_path)
            logo.height = 3.5
            logo.move_to(ORIGIN)
        else:
            # Fallback: create text logo
            logo = Text("DRP", font_size=120, color=GOLD, weight="BOLD")
        
        # Logo animation: scale from 0.85 to 1.0 with fade
        logo.set_opacity(0)
        logo.scale(0.85)
        self.add(logo)
        
        self.play(
            logo.animate(rate_func=smooth, run_time=1.5)
                .scale(1.0 / 0.85)
                .set_opacity(1.0),
            Flash(logo, color=EMERALD, flash_radius=2.0, run_time=1.5)
        )
        self.wait(0.5)
        
        # Add glow effect
        logo_glow = logo.copy()
        logo_glow.set_stroke(color=EMERALD, width=8, opacity=0.4)
        logo_glow.scale(1.1)
        self.add(logo_glow)
        self.play(
            logo_glow.animate(rate_func=there_and_back, run_time=2.0)
                .scale(1.15)
                .set_stroke(opacity=0.6)
        )
        self.wait(0.5)
        
        # Brand name text
        brand_text = Text(
            "Decentralized Rights Protocol",
            font_size=36,
            color=EMERALD,
            weight="MEDIUM"
        ).next_to(logo, DOWN, buff=0.8)
        
        brand_text.set_opacity(0)
        self.play(
            FadeIn(brand_text, shift=UP * 0.3, run_time=1.2, rate_func=smooth)
        )
        self.wait(2.0)
        
        # Subtle pulse
        self.play(
            logo.animate(rate_func=there_and_back, run_time=1.5).scale(1.05),
            brand_text.animate(rate_func=there_and_back, run_time=1.5).scale(1.05)
        )
        self.wait(1.5)
        
        # Exit (use Group so ImageMobject logo is allowed)
        all_elements = Group(logo, logo_glow, brand_text, bg)
        self.play(
            FadeOut(all_elements, shift=DOWN * 0.3, run_time=1.2, rate_func=smooth)
        )
        self.wait(0.3)
