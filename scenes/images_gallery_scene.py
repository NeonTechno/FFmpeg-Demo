"""
Images Gallery Scene — DRP in Action walkthrough
Enhanced with proper spacing, visible captions, and audio support
Duration: ~75 seconds (2250 frames at 30fps)
"""

from manim import *
from utils.colors import *
from utils.animations import *
from utils.text_containers import fit_text_in_container, ensure_text_in_bounds
from utils.typography import create_standardized_text, improve_text_contrast
from utils.spacing import (
    standardize_vertical_spacing, 
    MESSAGE_VERTICAL_SPACING,
    create_sequential_message_animation
)
import os


class ImagesGalleryScene(Scene):
    """DRP in Action: Phone demo walkthrough with Ken Burns effect, audio, and clean layout"""
    
    def construct(self):
        self.camera.background_color = DARK_BG
        
        # Audio will be added via FFmpeg post-processing in render.sh
        # Store audio paths for reference (used in post-processing)
        self.bg_music_path = os.path.join("media", "audio", "Aylex - Event (freetouse.com).mp3")
        self.narration_path = os.path.join("media", "audio", "ElevenLabs_2026-03-03T18_00_52_Rachel_pre_sp100_s50_sb75_se0_b_m2.mp3")
        
        # Gradient background
        bg = gradient_background()
        self.add(bg)
        
        # Title with enhanced visibility
        title = create_standardized_text(
            "DRP in Action",
            style="title",
            color=EMERALD
        )
        title = enhanced_text_glow(title, glow_color=EMERALD, glow_intensity=0.8)
        title.to_edge(UP, buff=0.8)
        
        self.play(entrance_fade(title, shift=UP * 0.3, run_time=1.2))
        self.wait(0.3)
        
        # Subtitle with better contrast and positioning
        subtitle = create_standardized_text(
            "A quick walkthrough of how the DRP Sovereign Interface turns real-world\ncontributions into quantum-safe, AI-verified on-chain trust.",
            style="caption",
            color=CLEAN_WHITE  # Changed from MUTED_WHITE for better visibility
        )
        subtitle = improve_text_contrast(subtitle)
        subtitle.next_to(title, DOWN, buff=0.5)
        
        self.play(FadeIn(subtitle, shift=UP * 0.2, run_time=1.0, rate_func=smooth))
        self.wait(0.5)
        
        # Demo steps
        demo_steps = [
            {
                "filename": "drpstatus.jpeg",
                "title": "See your sovereign DRP status",
                "caption": "A quantum-safe dashboard shows your current trust score, RIGHTS supply, and Elder activity.",
                "narration_start": 0.0,  # Timing for narration sync
            },
            {
                "filename": "sub_activity.jpeg",
                "title": "Submit a real-world activity signal",
                "caption": "You log verified contributions — like education, sustainability, or community work — without exposing raw data.",
                "narration_start": 13.0,
            },
            {
                "filename": "track_on_chain.jpeg",
                "title": "Track contributions on-chain",
                "caption": "The contribution ledger records PoAT events with encrypted evidence, preserving privacy and integrity.",
                "narration_start": 26.0,
            },
            {
                "filename": "vote.jpeg",
                "title": "Vote with RIGHTS in protocol governance",
                "caption": "You help steer upgrades — from water rights oracles to post-quantum signatures — using RIGHTS voting power.",
                "narration_start": 39.0,
            },
            {
                "filename": "Bridge.jpeg",
                "title": "Bridge your DRP state to other networks",
                "caption": "A universal network bridge anchors your verified status into external ecosystems without leaking sensitive data.",
                "narration_start": 52.0,
            },
        ]
        
        # Phone frame - positioned left with more space
        phone_frame = RoundedRectangle(
            width=2.2,
            height=3.8,
            corner_radius=0.25,
            stroke_color=EMERALD,
            stroke_width=3.5,
            fill_color=BLACK,
            fill_opacity=0.95
        ).move_to(LEFT * 4.0 + DOWN * 0.2)  # Moved further left and slightly down
        
        # Text panel - positioned right with better spacing
        text_panel = RoundedRectangle(
            width=7.0,  # Increased width for better text display
            height=3.5,  # Increased height for captions
            corner_radius=0.3,
            fill_color=PANEL_BG,
            fill_opacity=0.85,  # Increased opacity for better visibility
            stroke_color=EMERALD,
            stroke_width=2.5
        ).move_to(RIGHT * 2.8 + DOWN * 0.2)  # Moved further right and slightly down
        
        # Animate each step
        for step_idx, step in enumerate(demo_steps):
            # Load image
            image_path = os.path.join("assets", step["filename"])
            image = None
            if os.path.exists(image_path):
                from utils.image_optimization import smart_image_fit
                image = smart_image_fit(image_path, phone_frame, fit_mode="cover")
                image.set_opacity(0)
                self.add(image)
            
            # Step title - properly fitted and visible
            step_title = create_standardized_text(
                step["title"],
                style="heading",
                color=EMERALD,
                weight="BOLD"
            )
            step_title = enhanced_text_glow(step_title, glow_color=EMERALD, glow_intensity=0.6)
            # Fit title to panel width
            step_title = fit_text_in_container(
                step_title, text_panel.width * 0.88, text_panel.height * 0.2
            )
            step_title.move_to(text_panel.get_center() + UP * 1.0)  # Higher position
            
            # Step caption - properly fitted with better visibility
            step_caption = create_standardized_text(
                step["caption"],
                style="body",  # Changed from caption to body for better readability
                color=CLEAN_WHITE,
                weight="NORMAL"
            )
            step_caption = improve_text_contrast(step_caption)
            # Fit caption to panel - ensure it's visible
            step_caption = fit_text_in_container(
                step_caption, text_panel.width * 0.88, text_panel.height * 0.55
            )
            step_caption.move_to(text_panel.get_center() + DOWN * 0.1)  # Centered better
            
            # Step number
            step_num = create_standardized_text(
                f"Step {step_idx + 1} of {len(demo_steps)}",
                style="small",
                color=MUTED_WHITE,
                weight="MEDIUM"
            )
            step_num.move_to(text_panel.get_center() + DOWN * 1.4)
            
            # Group text content with proper spacing
            text_content = VGroup(step_title, step_caption, step_num)
            text_content = standardize_vertical_spacing(
                text_content, spacing=MESSAGE_VERTICAL_SPACING * 1.2
            )
            
            # Ensure all text is within panel bounds
            for text_elem in text_content:
                if isinstance(text_elem, VGroup):
                    # Handle VGroup (from enhanced_text_glow)
                    for sub_elem in text_elem:
                        ensure_text_in_bounds(sub_elem, text_panel, padding=0.15)
                else:
                    ensure_text_in_bounds(text_elem, text_panel, padding=0.15)
            
            # Fade in phone frame and text panel on first step
            if step_idx == 0:
                self.play(
                    fade_in_with_scale(phone_frame, start_scale=0.9, end_scale=1.0, run_time=1.0),
                    fade_in_with_scale(text_panel, start_scale=0.9, end_scale=1.0, run_time=1.0)
                )
            
            # Fade in image
            if image:
                self.play(
                    fade_in_with_scale(image, start_scale=0.95, end_scale=1.0, run_time=1.0)
                )
            
            # Narration timing is handled in post-processing via render.sh
            # Each step has narration_start timestamp for sync
            
            # Fade in text content with sequential animation
            self.play(
                create_sequential_message_animation(
                    text_content, entrance_delay=0.12, run_time_per_message=0.7
                )
            )
            
            # Enhanced Ken Burns effect
            if image:
                self.play(
                    ken_burns_effect(
                        image, start_scale=1.0, end_scale=1.05,
                        pan_direction=UP * 0.08, run_time=12.0
                    )
                )
            
            self.wait(1.0)
            
            # Fade out text and image (keep phone frame and text panel)
            if step_idx < len(demo_steps) - 1:
                self.play(
                    FadeOut(text_content, shift=DOWN * 0.2, run_time=0.8, rate_func=smooth),
                    FadeOut(image, run_time=0.8, rate_func=smooth) if image else AnimationGroup()
                )
        
        # Exit
        all_elements = VGroup(title, subtitle, phone_frame, text_panel, bg)
        if image:
            all_elements.add(image)
        self.play(
            FadeOut(all_elements, shift=DOWN * 0.3, run_time=1.5, rate_func=smooth)
        )
        self.wait(0.3)
