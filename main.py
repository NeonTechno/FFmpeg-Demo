"""
DRP Demo — Main Scene Orchestrator
====================================
Complete DRP demo video with all scenes integrated.
Matches Remotion structure and timing.

Render with:
    cd drp_video
    python3 -m manim -pqh main.py DRPDemo
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import numpy as np
from manim import *
from utils.colors import *
from utils.animations import *
from utils.text_containers import (
    fit_text_in_container, create_text_with_background,
    ensure_text_in_bounds, create_contained_text_group
)
from utils.image_optimization import (
    optimize_image_for_frame, smart_image_fit,
    remove_letterboxing, center_image_in_frame
)
from utils.spacing import (
    standardize_vertical_spacing, standardize_horizontal_spacing,
    create_indexed_message_group, create_sequential_message_animation,
    STANDARD_VERTICAL_SPACING, STANDARD_HORIZONTAL_SPACING,
    TITLE_SUBTITLE_SPACING, MESSAGE_VERTICAL_SPACING
)
from utils.typography import (
    create_standardized_text, improve_text_contrast,
    add_text_shadow, create_typography_hierarchy
)


class DRPDemo(Scene):
    """Complete DRP Demo — all scenes integrated with smooth transitions."""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Play all scenes sequentially
        self.play_intro()
        self.transition_fade()
        self.play_logo()
        self.transition_fade()
        self.play_problem()
        self.transition_fade()
        self.play_solution()
        self.transition_fade()
        self.play_how_it_works()
        self.transition_fade()
        self.play_images_gallery()
        self.transition_fade()
        self.play_impact()
        self.transition_fade()
        self.play_outro()
        self.final_fade()
    
    def transition_fade(self, duration=0.5):
        """Smooth crossfade transition between scenes with enhanced easing."""
        if self.mobjects:
            self.play(FadeOut(*self.mobjects, run_time=duration, rate_func=smooth))
        self.wait(0.2)
    
    def play_intro(self):
        """Scene 1: Opening hook with philosophical question."""
        bg = gradient_background()
        self.add(bg)
        
        # Use standardized typography
        title = create_standardized_text(
            "How does society measure value?",
            style="title",
            color=CLEAN_WHITE
        )
        title = add_text_shadow(title, shadow_opacity=0.6)
        title.move_to(UP * 0.5)
        
        subtitle = create_standardized_text(
            "Introducing Decentralized Rights Protocol",
            style="subtitle",
            color=EMERALD
        )
        subtitle = add_text_shadow(subtitle, shadow_opacity=0.4)
        subtitle.next_to(title, DOWN, buff=TITLE_SUBTITLE_SPACING)
        
        # Enhanced entrance animations
        self.play(
            fade_in_with_scale(title, start_scale=0.9, end_scale=1.0, run_time=2.5)
        )
        self.wait(0.5)
        self.play(
            slide_in_text(subtitle, direction=DOWN, distance=0.5, run_time=1.5)
        )
        self.wait(2.0)
        # Subtle zoom effect with smooth easing
        self.play(
            cinematic_zoom(title, start_scale=1.0, end_scale=1.05, run_time=2.0),
            cinematic_zoom(subtitle, start_scale=1.0, end_scale=1.05, run_time=2.0)
        )
        self.wait(1.0)
    
    def play_logo(self):
        """Scene 2: DRP logo reveal with enhanced effects."""
        bg = gradient_background()
        self.add(bg)
        
        logo_path = os.path.join("assets", "DRP-logo.jpeg")
        if os.path.exists(logo_path):
            logo = ImageMobject(logo_path)
            logo.height = 3.5
            logo.move_to(ORIGIN)
            logo.set_opacity(0)
            logo.scale(0.85)
            self.add(logo)
            self.play(
                fade_in_with_scale(logo, start_scale=0.85, end_scale=1.0, run_time=1.5),
                Flash(logo, color=EMERALD, flash_radius=2.0, run_time=1.5)
            )
        else:
            logo = create_standardized_text("DRP", style="title", color=GOLD)
            logo.scale(2.5)
            self.play(GrowFromCenter(logo, run_time=1.5, rate_func=smooth))
        
        brand_text = create_standardized_text(
            "Decentralized Rights Protocol",
            style="subtitle",
            color=EMERALD
        )
        brand_text = add_text_shadow(brand_text, shadow_opacity=0.4)
        brand_text.next_to(logo, DOWN, buff=STANDARD_VERTICAL_SPACING)
        
        self.wait(0.5)
        self.play(
            slide_in_text(brand_text, direction=UP, distance=0.3, run_time=1.2)
        )
        self.wait(2.0)
        self.play(
            logo.animate(rate_func=there_and_back, run_time=1.5).scale(1.05)
        )
        self.wait(1.5)
    
    def play_problem(self):
        """Scene 3: Problem statement with standardized spacing."""
        bg = gradient_background()
        self.add(bg)
        
        title = create_standardized_text(
            "Current systems reward financial capital",
            style="title",
            color=EMERALD
        )
        title = enhanced_text_glow(title, glow_color=EMERALD, glow_intensity=0.8)
        title.to_edge(UP, buff=1.2)
        
        self.play(entrance_fade(title, shift=UP * 0.4, run_time=1.5))
        
        subtitle = create_standardized_text(
            "While overlooking meaningful human contribution",
            style="body",
            color=MUTED_WHITE
        )
        subtitle = improve_text_contrast(subtitle)
        subtitle.next_to(title, DOWN, buff=TITLE_SUBTITLE_SPACING)
        
        self.play(slide_in_text(subtitle, direction=UP, distance=0.3, run_time=1.2))
        self.wait(1.0)
        
        items = [
            ("👥", "Mentorship"),
            ("📚", "Learning effort"),
            ("🤝", "Community service"),
            ("🌱", "Sustainability actions"),
        ]
        
        item_cards = VGroup()
        for icon, label in items:
            card = RoundedRectangle(
                width=2.8, height=1.8, corner_radius=0.3,
                fill_color=PANEL_BG, fill_opacity=0.7,
                stroke_color=EMERALD, stroke_width=2
            )
            icon_text = Text(icon, font_size=48)
            label_text = create_standardized_text(
                label, style="caption", color=EMERALD, weight="MEDIUM"
            )
            content = VGroup(icon_text, label_text)
            content = standardize_vertical_spacing(content, spacing=0.3)
            content.move_to(card.get_center())
            item_cards.add(VGroup(card, content))
        
        item_cards = standardize_horizontal_spacing(
            item_cards, spacing=STANDARD_HORIZONTAL_SPACING
        )
        item_cards.move_to(DOWN * 0.5)
        
        self.play(
            LaggedStart(
                *[fade_in_with_scale(card, start_scale=0.9, end_scale=1.0, run_time=0.8) 
                  for card in item_cards],
                lag_ratio=0.2, run_time=2.5
            )
        )
        self.wait(2.0)
    
    def play_solution(self):
        """Scene 4: Human-centered framework with enhanced text containers."""
        bg = gradient_background()
        self.add(bg)
        
        flag_path = os.path.join("assets", "Flag-for-the-world.jpeg")
        if os.path.exists(flag_path):
            flag = ImageMobject(flag_path)
            flag.height = 2.5
            flag = optimize_image_for_frame(flag, 3.0, 2.5, fit_mode="cover")
            flag.move_to(UP * 1.5)
            flag.set_opacity(0)
            flag.scale(0.9)
            self.add(flag)
            self.play(
                fade_in_with_scale(flag, start_scale=0.9, end_scale=1.0, run_time=1.5),
                Flash(flag, color=EMERALD, flash_radius=1.5, run_time=1.5)
            )
            self.wait(0.5)
        
        title = create_standardized_text(
            "A human-centered framework for global impact",
            style="heading",
            color=EMERALD
        )
        title = enhanced_text_glow(title, glow_color=EMERALD, glow_intensity=0.7)
        title.move_to(UP * 0.3)
        
        self.play(slide_in_text(title, direction=UP, distance=0.4, run_time=1.5))
        self.wait(1.0)
        
        features = [
            ("🔐", "Quantum-safe security with NIST-approved CRYSTALS-Kyber and CRYSTALS-Dilithium."),
            ("🤖", "AI-verified consensus using Proof of Status (PoST) and Proof of Activity (PoAT)."),
            ("⚡", "Sustainability-first incentives that reward clean energy and real-world impact."),
            ("🌍", "Human-rights-centered design that preserves dignity, privacy, and local context."),
        ]
        
        for icon, text in features:
            card = RoundedRectangle(
                width=10.0, height=2.0, corner_radius=0.3,
                fill_color=PANEL_BG, fill_opacity=0.8,
                stroke_color=EMERALD, stroke_width=2.5
            )
            icon_text = Text(icon, font_size=40)
            text_obj = create_standardized_text(
                text, style="body", color=CLEAN_WHITE, weight="MEDIUM"
            )
            
            # Ensure text fits in card
            text_obj = fit_text_in_container(
                text_obj, card.width * 0.85, card.height * 0.85
            )
            
            content = VGroup(icon_text, text_obj)
            content = standardize_horizontal_spacing(content, spacing=0.5)
            content.move_to(card.get_center())
            
            card_group = VGroup(card, content)
            card_group.shift(LEFT * 12)
            self.add(card_group)
            self.play(
                card_group.animate(rate_func=smooth, run_time=2.0).shift(RIGHT * 12),
                Rotate(icon_text, angle=2*PI, run_time=2.0, rate_func=smooth)
            )
            self.wait(2.0)
            self.play(card_group.animate(rate_func=smooth, run_time=1.5).shift(LEFT * 12))
    
    def play_how_it_works(self):
        """Scene 5: How DRP works - 3 layers with standardized typography."""
        bg = gradient_background()
        self.add(bg)
        
        title = create_standardized_text(
            "How DRP Works",
            style="title",
            color=EMERALD
        )
        title = enhanced_text_glow(title, glow_color=EMERALD, glow_intensity=0.8)
        title.to_edge(UP, buff=1.2)
        
        self.play(entrance_fade(title, shift=UP * 0.4, run_time=1.5))
        self.wait(0.5)
        
        layers = [
            {"title": "Contribution Layer", "desc": "User submits action", "icon": "📝", "color": EMERALD},
            {"title": "Verification Layer", "desc": "AI + decentralized validation", "icon": "✅", "color": "#3b82f6"},
            {"title": "Contextual Trust Model", "desc": "Reputation within specific domains", "icon": "⭐", "color": "#a855f7"},
        ]
        
        for layer in layers:
            card = RoundedRectangle(
                width=6.5, height=3.0, corner_radius=0.3,
                fill_color=PANEL_BG, fill_opacity=0.8,
                stroke_color=ManimColor(layer["color"]), stroke_width=2.5
            )
            icon_text = Text(layer["icon"], font_size=48)
            title_text = create_standardized_text(
                layer["title"], style="heading", color=ManimColor(layer["color"])
            )
            desc_text = create_standardized_text(
                layer["desc"], style="body", color=CLEAN_WHITE, weight="MEDIUM"
            )
            
            # Ensure text fits in card
            title_text = fit_text_in_container(
                title_text, card.width * 0.9, card.height * 0.3
            )
            desc_text = fit_text_in_container(
                desc_text, card.width * 0.9, card.height * 0.4
            )
            
            header = VGroup(icon_text, title_text)
            header = standardize_horizontal_spacing(header, spacing=0.4)
            content = VGroup(header, desc_text)
            content = standardize_vertical_spacing(content, spacing=0.5)
            content.move_to(card.get_center())
            
            card_group = VGroup(card, content)
            card_group.shift(LEFT * 14)
            self.add(card_group)
            self.play(
                card_group.animate(rate_func=smooth, run_time=2.5).shift(RIGHT * 14),
                Rotate(icon_text, angle=2*PI, run_time=2.5, rate_func=smooth)
            )
            self.wait(2.5)
            if layer != layers[-1]:
                self.play(card_group.animate(rate_func=smooth, run_time=1.5).shift(LEFT * 14))
        self.wait(2.0)
    
    def play_images_gallery(self):
        """Scene 6: DRP in Action walkthrough with optimized image frames."""
        bg = gradient_background()
        self.add(bg)
        
        title = create_standardized_text(
            "DRP in Action",
            style="title",
            color=EMERALD
        )
        title = enhanced_text_glow(title, glow_color=EMERALD, glow_intensity=0.8)
        title.to_edge(UP, buff=1.0)
        
        self.play(entrance_fade(title, shift=UP * 0.3, run_time=1.2))
        
        subtitle = create_standardized_text(
            "A quick walkthrough of how the DRP Sovereign Interface turns real-world\ncontributions into quantum-safe, AI-verified on-chain trust.",
            style="caption",
            color=CLEAN_WHITE  # Changed for better visibility
        )
        subtitle = improve_text_contrast(subtitle)
        subtitle.next_to(title, DOWN, buff=STANDARD_VERTICAL_SPACING)
        
        self.play(slide_in_text(subtitle, direction=UP, distance=0.2, run_time=1.0))
        self.wait(0.5)
        
        # DRP in Action — map each new asset to its logical step:
        # 1) drpstatus.jpeg        → See your sovereign DRP status
        # 2) sub_activity.jpeg     → Submit a real-world activity signal
        # 3) track_on_chain.jpeg   → Track contributions on-chain
        # 4) vote.jpeg             → Vote with RIGHTS in protocol governance
        # 5) Bridge.jpeg           → Bridge your DRP state to other networks
        demo_steps = [
            {"filename": "drpstatus.jpeg", "title": "See your sovereign DRP status", "caption": "A quantum-safe dashboard shows your current trust score, RIGHTS supply, and Elder activity."},
            {"filename": "sub_activity.jpeg", "title": "Submit a real-world activity signal", "caption": "You log verified contributions — like education, sustainability, or community work — without exposing raw data."},
            {"filename": "track_on_chain.jpeg", "title": "Track contributions on-chain", "caption": "The contribution ledger records PoAT events with encrypted evidence, preserving privacy and integrity."},
            {"filename": "vote.jpeg", "title": "Vote with RIGHTS in protocol governance", "caption": "You help steer upgrades — from water rights oracles to post-quantum signatures — using RIGHTS voting power."},
            {"filename": "Bridge.jpeg", "title": "Bridge your DRP state to other networks", "caption": "A universal network bridge anchors your verified status into external ecosystems without leaking sensitive data."},
        ]
        
        phone_frame = RoundedRectangle(
            width=2.2, height=3.8, corner_radius=0.25,
            stroke_color=EMERALD, stroke_width=3.5,
            fill_color=BLACK, fill_opacity=0.95
        ).move_to(LEFT * 4.0 + DOWN * 0.2)  # Better spacing to prevent overlap
        
        text_panel = RoundedRectangle(
            width=7.0, height=3.5, corner_radius=0.3,
            fill_color=PANEL_BG, fill_opacity=0.85,
            stroke_color=EMERALD, stroke_width=2.5
        ).move_to(RIGHT * 2.8 + DOWN * 0.2)  # Better spacing to prevent overlap
        
        for step_idx, step in enumerate(demo_steps):
            if step_idx == 0:
                self.play(
                    fade_in_with_scale(phone_frame, start_scale=0.95, end_scale=1.0, run_time=1.0),
                    fade_in_with_scale(text_panel, start_scale=0.95, end_scale=1.0, run_time=1.0)
                )
            
            image_path = os.path.join("assets", step["filename"])
            image = None
            if os.path.exists(image_path):
                # Use smart image fitting to optimize for frame
                image = smart_image_fit(image_path, phone_frame, fit_mode="cover")
                image.set_opacity(0)
                self.add(image)
                self.play(
                    fade_in_with_scale(image, start_scale=0.95, end_scale=1.0, run_time=1.0)
                )
            
            # Create text with proper container fitting
            step_title = create_standardized_text(
                step["title"], style="heading", color=EMERALD
            )
            step_title = enhanced_text_glow(step_title, glow_color=EMERALD, glow_intensity=0.6)
            step_title = fit_text_in_container(
                step_title, text_panel.width * 0.88, text_panel.height * 0.2
            )
            step_title.move_to(text_panel.get_center() + UP * 1.0)  # Higher position for better visibility
            
            step_caption = create_standardized_text(
                step["caption"], style="body", color=CLEAN_WHITE  # Changed to body for better readability
            )
            step_caption = improve_text_contrast(step_caption)
            step_caption = fit_text_in_container(
                step_caption, text_panel.width * 0.88, text_panel.height * 0.55
            )
            step_caption.move_to(text_panel.get_center() + DOWN * 0.1)  # Better centered position
            
            step_num = create_standardized_text(
                f"Step {step_idx + 1} of {len(demo_steps)}",
                style="small",
                color=MUTED_WHITE
            )
            step_num.move_to(text_panel.get_center() + DOWN * 1.2)
            
            text_content = VGroup(step_title, step_caption, step_num)
            text_content = standardize_vertical_spacing(
                text_content, spacing=MESSAGE_VERTICAL_SPACING * 1.2  # Increased spacing
            )
            
            # Ensure all text is within panel bounds
            for text_elem in text_content:
                if isinstance(text_elem, VGroup):
                    # Handle VGroup (from enhanced_text_glow)
                    for sub_elem in text_elem:
                        ensure_text_in_bounds(sub_elem, text_panel, padding=0.15)
                else:
                    ensure_text_in_bounds(text_elem, text_panel, padding=0.15)
            
            self.play(
                create_sequential_message_animation(
                    text_content, entrance_delay=0.15, run_time_per_message=0.8
                )
            )
            
            # Enhanced Ken Burns effect with smooth easing
            if image:
                self.play(
                    ken_burns_effect(
                        image, start_scale=1.0, end_scale=1.05,
                        pan_direction=UP * 0.1, run_time=12.0
                    )
                )
            
            self.wait(1.0)
            if step_idx < len(demo_steps) - 1:
                self.play(
                    FadeOut(text_content, shift=DOWN * 0.2, run_time=0.8, rate_func=smooth),
                    FadeOut(image, run_time=0.8, rate_func=smooth) if image else AnimationGroup()
                )
    
    def play_impact(self):
        """Scene 7: Impact & Vision with standardized spacing."""
        bg = gradient_background()
        self.add(bg)
        
        title = create_standardized_text(
            "Impact & Vision",
            style="title",
            color=EMERALD
        )
        title = enhanced_text_glow(title, glow_color=EMERALD, glow_intensity=0.8)
        title.to_edge(UP, buff=1.2)
        
        self.play(entrance_fade(title, shift=UP * 0.4, run_time=1.5))
        self.wait(0.5)
        
        impacts = [
            ("🛡️", "Protect human rights data with quantum-safe security."),
            ("💎", "Realign incentives around verified, real-world contributions."),
            ("🤝", "Support marginalized communities and human-rights defenders."),
            ("🌐", "Accelerate UN Sustainable Development Goals through transparent governance."),
        ]
        
        for icon, text in impacts:
            card = RoundedRectangle(
                width=9.0, height=2.2, corner_radius=0.3,
                fill_color=PANEL_BG, fill_opacity=0.8,
                stroke_color=EMERALD, stroke_width=2.5
            )
            icon_text = Text(icon, font_size=44)
            text_obj = create_standardized_text(
                text, style="body", color=CLEAN_WHITE, weight="MEDIUM"
            )
            
            # Ensure text fits in card
            text_obj = fit_text_in_container(
                text_obj, card.width * 0.8, card.height * 0.85
            )
            
            content = VGroup(icon_text, text_obj)
            content = standardize_horizontal_spacing(content, spacing=0.5)
            content.move_to(card.get_center())
            
            card_group = VGroup(card, content)
            card_group.shift(LEFT * 12)
            self.add(card_group)
            self.play(card_group.animate(rate_func=smooth, run_time=2.0).shift(RIGHT * 12))
            self.wait(2.5)
            self.play(
                card_group.animate(rate_func=there_and_back, run_time=1.0).scale(1.08),
                Flash(card_group[0], color=EMERALD, flash_radius=0.8, run_time=1.0)
            )
            self.wait(1.0)
            if icon != impacts[-1][0]:
                self.play(card_group.animate(rate_func=smooth, run_time=1.5).shift(LEFT * 12))
        self.wait(2.0)
    
    def play_outro(self):
        """Scene 8: Closing with logo and tagline - enhanced typography."""
        bg = gradient_background()
        self.add(bg)
        
        logo_path = os.path.join("assets", "DRP-logo.jpeg")
        if os.path.exists(logo_path):
            logo = ImageMobject(logo_path)
            logo.height = 3.0
            logo = optimize_image_for_frame(logo, 3.5, 3.0, fit_mode="contain")
            logo.move_to(UP * 0.8)
            logo.set_opacity(0)
            logo.scale(0.9)
            self.add(logo)
            self.play(
                fade_in_with_scale(logo, start_scale=0.9, end_scale=1.0, run_time=1.5),
                Flash(logo, color=GOLD, flash_radius=2.0, run_time=1.5)
            )
        else:
            logo = create_standardized_text("DRP", style="title", color=GOLD)
            logo.scale(2.0)
            logo.move_to(UP * 0.8)
            self.play(GrowFromCenter(logo, run_time=1.5, rate_func=smooth))
        
        self.wait(0.5)
        
        brand_text = create_standardized_text(
            "Decentralized Rights Protocol",
            style="subtitle",
            color=EMERALD
        )
        brand_text = add_text_shadow(brand_text, shadow_opacity=0.4)
        brand_text.next_to(logo, DOWN, buff=STANDARD_VERTICAL_SPACING)
        
        self.play(slide_in_text(brand_text, direction=UP, distance=0.3, run_time=1.2))
        self.wait(0.5)
        
        tagline = create_standardized_text(
            "Recognizing contribution. Preserving dignity.",
            style="body",
            color=GOLD
        )
        tagline.next_to(brand_text, DOWN, buff=STANDARD_VERTICAL_SPACING)
        
        # Enhanced word-by-word reveal
        self.play(
            typewriter_effect(tagline, run_time=2.5)
        )
        self.wait(1.0)
        # Use Group so we can include ImageMobject (logo) safely
        all_content = Group(logo, brand_text, tagline)
        self.play(
            all_content.animate(rate_func=there_and_back, run_time=2.0).scale(1.05),
            Flash(logo, color=GOLD, flash_radius=2.5, run_time=2.0)
        )
        self.wait(2.0)
    
    def final_fade(self):
        """Final fade out."""
        if self.mobjects:
            self.play(FadeOut(*self.mobjects, run_time=2.0, rate_func=smooth))
        self.wait(0.5)
