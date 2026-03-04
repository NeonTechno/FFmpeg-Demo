"""
DRP Video — Reusable animation helpers
========================================
Entrance / exit patterns, gradient backgrounds, cinematic utilities.
Enhanced with parallax, network graphs, token flows, Ken Burns effects.
"""

from typing import Optional, List, Tuple
import numpy as np
from manim import (
    VGroup, Rectangle, Text, FadeIn, FadeOut, ImageMobject,
    rate_functions, LEFT, RIGHT, UP, DOWN, ORIGIN,
    smooth, linear, there_and_back, rush_into, rush_from,
    config, Write, GrowFromCenter, Transform,
    MoveToTarget, AnimationGroup, LaggedStart, Succession,
    ShrinkToCenter, MathTex, Dot, Line, Circle, Arrow,
    RoundedRectangle, CurvedArrow, Polygon, Annulus,
    Flash, ApplyWave, Create, Rotate, ScaleInPlace,
    BLACK,
    rate_functions as rf,
)
from utils.colors import *


def gradient_background() -> VGroup:
    """Create a premium two-tone gradient background rectangle."""
    bg = Rectangle(
        width=config.frame_width + 1,
        height=config.frame_height + 1,
        fill_opacity=1,
        stroke_width=0,
    )
    bg.set_color(color=[DARK_BG, DEEP_BLUE])
    bg.move_to(ORIGIN)
    return bg


def cinematic_title(
    line1: str,
    line2: Optional[str] = None,
    *,
    color1=CLEAN_WHITE,
    color2=EMERALD,
    font_size_1: int = 52,
    font_size_2: int = 36,
) -> VGroup:
    """Return a VGroup with one or two centered title lines."""
    t1 = Text(line1, font_size=font_size_1, color=color1, weight="BOLD")
    group = VGroup(t1)
    if line2:
        t2 = Text(line2, font_size=font_size_2, color=color2)
        group.add(t2)
        group.arrange(DOWN, buff=0.5)
    group.move_to(ORIGIN)
    return group


def entrance_fade(mobject, shift=UP * 0.4, run_time=1.2):
    """Standard entrance: fade-in + slight upward drift."""
    return FadeIn(mobject, shift=shift, run_time=run_time, rate_func=smooth)


def exit_fade(mobject, shift=DOWN * 0.3, run_time=0.9):
    """Standard exit: fade-out + slight downward drift."""
    return FadeOut(mobject, shift=shift, run_time=run_time, rate_func=smooth)


def lagged_write(mobjects, lag_ratio=0.15, run_time=2.0):
    """Write a list of mobjects with a staggered lag."""
    return LaggedStart(
        *[FadeIn(m, shift=UP * 0.3) for m in mobjects],
        lag_ratio=lag_ratio,
        run_time=run_time,
        rate_func=smooth,
    )


def section_divider(hold: float = 0.5):
    """Returns the wait duration for a beat between sections."""
    return hold


def word_reveal_animation(text_obj: Text, words: List[str], frame: int, words_per_second: float = 2.5):
    """Animate text word by word with smooth reveals."""
    # This is a helper for scene-level word reveals
    pass


def glow_text_effect(text_obj: Text, intensity: float = 1.0, color=EMERALD):
    """Apply glow effect to text based on intensity."""
    # Glow is typically handled via stroke_width and opacity
    text_obj.set_stroke(color=color, width=2 + intensity * 3, opacity=0.3 + intensity * 0.4)
    return text_obj


def ken_burns_effect(image: ImageMobject, start_scale: float = 1.0, end_scale: float = 1.05, 
                     pan_direction: np.ndarray = UP * 0.1, run_time: float = 15.0):
    """Apply Ken Burns effect: slow zoom and pan for cinematic feel."""
    # Single chained animate to avoid conflicting dual-animations on the same object
    return image.animate(rate_func=smooth, run_time=run_time).scale(
        end_scale / start_scale
    ).shift(pan_direction)


def network_graph_animation(num_nodes: int = 8, center_node: bool = True, 
                           color=EMERALD, radius: float = 1.5) -> Tuple[VGroup, List]:
    """Create animated network graph for decentralization visualization."""
    nodes = VGroup()
    edges = VGroup()
    positions = []
    
    if center_node:
        positions.append(ORIGIN)
        nodes.add(Dot(point=ORIGIN, radius=0.08, color=GOLD, fill_opacity=0.9))
    
    # Arrange nodes in circle
    for i in range(num_nodes):
        angle = i * 2 * np.pi / num_nodes
        pos = np.array([radius * np.cos(angle), radius * np.sin(angle), 0])
        positions.append(pos)
        nodes.add(Dot(point=pos, radius=0.06, color=color, fill_opacity=0.7))
    
    # Connect nodes (center to outer, and nearby outer nodes)
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            dist = np.linalg.norm(positions[i] - positions[j])
            if i == 0 or (dist < radius * 1.3 and i > 0):
                edges.add(Line(
                    positions[i], positions[j],
                    stroke_color=color,
                    stroke_width=1.5,
                    stroke_opacity=0.3
                ))
    
    network = VGroup(edges, nodes)
    return network, positions


def token_flow_animation(start_pos: np.ndarray, end_pos: np.ndarray, 
                         color=EMERALD, num_particles: int = 5) -> VGroup:
    """Create animated token flow between two positions."""
    particles = VGroup()
    for i in range(num_particles):
        particles.add(Dot(
            radius=0.08,
            color=color,
            fill_opacity=0.8
        ).move_to(start_pos))
    return particles


def parallax_layers(foreground: VGroup, midground: VGroup, background: VGroup,
                   camera_shift: np.ndarray = RIGHT * 0.2):
    """Apply parallax effect with different layer movements."""
    # Foreground moves more, background moves less
    return AnimationGroup(
        foreground.animate.shift(camera_shift * 1.5),
        midground.animate.shift(camera_shift * 1.0),
        background.animate.shift(camera_shift * 0.5),
        run_time=1.0,
        rate_func=smooth
    )


def animated_card(content: VGroup, color=EMERALD, glow_color=EMERALD, 
                 border_width: float = 2.0) -> VGroup:
    """Create an animated card with glow effect."""
    card_bg = RoundedRectangle(
        width=4.0,
        height=2.5,
        corner_radius=0.3,
        fill_color=color,
        fill_opacity=0.15,
        stroke_color=glow_color,
        stroke_width=border_width
    )
    content.move_to(card_bg.get_center())
    return VGroup(card_bg, content)


def emphasis_animation(mobject, scale_factor: float = 1.15, run_time: float = 0.4):
    """Add emphasis animation: scale up then back down."""
    return Succession(
        mobject.animate(rate_func=rf.rush_into).scale(scale_factor),
        mobject.animate(rate_func=rf.rush_from).scale(1.0 / scale_factor),
        run_time=run_time
    )


def smooth_entrance(mobject, direction=UP, distance: float = 0.5, run_time: float = 1.2):
    """Smooth entrance with anticipation: slight overshoot then settle."""
    return Succession(
        FadeIn(mobject, shift=direction * distance, run_time=run_time * 0.8, rate_func=rf.rush_into),
        mobject.animate(rate_func=rf.rush_from, run_time=run_time * 0.2).shift(-direction * distance * 0.2)
    )


def smooth_exit(mobject, direction=DOWN, distance: float = 0.4, run_time: float = 1.0):
    """Smooth exit with easing."""
    return FadeOut(mobject, shift=direction * distance, run_time=run_time, rate_func=smooth)


def micro_motion(mobject, amplitude: float = 0.05, frequency: float = 0.5):
    """Add subtle continuous micro-motion for visual interest."""
    # This would be applied continuously in scene
    pass


def enhanced_text_glow(
    text_obj: Text,
    glow_color=EMERALD,
    glow_intensity: float = 1.0,
    shadow_offset: float = 0.05
) -> VGroup:
    """
    Create enhanced text with glow and shadow effects for better readability.
    
    Args:
        text_obj: Text object to enhance
        glow_color: Color of glow effect
        glow_intensity: Intensity of glow (0.0 to 2.0)
        shadow_offset: Offset for shadow effect
    
    Returns:
        VGroup with text, glow, and shadow layers
    """
    # Create shadow layer
    shadow = text_obj.copy()
    shadow.set_color(BLACK)
    shadow.set_opacity(0.4)
    shadow.shift(np.array([shadow_offset, -shadow_offset, 0]))
    
    # Create glow layer (multiple layers for smooth glow)
    glow_layers = VGroup()
    for i in range(3):
        glow = text_obj.copy()
        glow.set_stroke(
            color=glow_color,
            width=2 + i * 2 * glow_intensity,
            opacity=0.2 * glow_intensity / (i + 1)
        )
        glow_layers.add(glow)
    
    # Combine layers: shadow, glow, text
    return VGroup(shadow, glow_layers, text_obj)


def typewriter_effect(text_obj: Text, run_time: float = 2.0, rate_func=smooth):
    """
    Create typewriter effect animation for text.
    
    Args:
        text_obj: Text object to animate
        run_time: Duration of animation
        rate_func: Rate function for animation
    
    Returns:
        AnimationGroup for typewriter effect
    """
    from manim import Write, Succession, AnimationGroup
    
    # Split text into characters
    chars = [text_obj[i] for i in range(len(text_obj))]
    
    # Create write animation for each character
    animations = []
    for i, char in enumerate(chars):
        char.set_opacity(0)
        animations.append(
            FadeIn(char, run_time=run_time / len(chars), rate_func=rate_func)
        )
    
    return LaggedStart(*animations, lag_ratio=0.05, run_time=run_time)


def slide_in_text(
    text_obj,
    direction=LEFT,
    distance: float = 2.0,
    run_time: float = 1.2,
    rate_func=smooth
):
    """
    Create smooth slide-in animation for text.
    
    Args:
        text_obj: Text object or VGroup to animate
        direction: Direction to slide from
        distance: Distance to slide
        run_time: Duration of animation
        rate_func: Rate function
    
    Returns:
        AnimationGroup for slide-in effect
    """
    start_pos = text_obj.get_center()
    text_obj.shift(direction * distance)
    
    # Set opacity based on type
    if hasattr(text_obj, 'set_opacity'):
        text_obj.set_opacity(0)
        # Create animation with opacity change
        anim = text_obj.animate(rate_func=rate_func, run_time=run_time).shift(-direction * distance).set_opacity(1.0)
    elif isinstance(text_obj, VGroup):
        for mobj in text_obj:
            if hasattr(mobj, 'set_opacity'):
                mobj.set_opacity(0)
        # Create animation without explicit opacity (will be handled by FadeIn if needed)
        anim = text_obj.animate(rate_func=rate_func, run_time=run_time).shift(-direction * distance)
        # Also fade in
        return AnimationGroup(
            anim,
            FadeIn(text_obj, run_time=run_time, rate_func=rate_func)
        )
    else:
        anim = text_obj.animate(rate_func=rate_func, run_time=run_time).shift(-direction * distance)
    
    return AnimationGroup(anim)


def fade_in_with_scale(
    mobject,
    start_scale: float = 0.8,
    end_scale: float = 1.0,
    run_time: float = 1.2,
    rate_func=smooth
):
    """
    Fade in with scale animation for smooth entrance.
    
    Args:
        mobject: Object to animate
        start_scale: Starting scale
        end_scale: Ending scale
        run_time: Duration
        rate_func: Rate function
    
    Returns:
        AnimationGroup
    """
    mobject.scale(start_scale)
    mobject.set_opacity(0)
    
    return AnimationGroup(
        mobject.animate(rate_func=rate_func, run_time=run_time)
            .scale(end_scale / start_scale)
            .set_opacity(1.0)
    )


def smooth_color_transition(
    mobject,
    start_color,
    end_color,
    run_time: float = 2.0,
    rate_func=smooth
):
    """
    Smooth color transition animation.
    
    Args:
        mobject: Object to animate
        start_color: Starting color
        end_color: Ending color
        run_time: Duration
        rate_func: Rate function
    
    Returns:
        Animation
    """
    mobject.set_color(start_color)
    return mobject.animate(rate_func=rate_func, run_time=run_time).set_color(end_color)


def cinematic_zoom(
    mobject,
    start_scale: float = 1.0,
    end_scale: float = 1.1,
    run_time: float = 3.0,
    rate_func=smooth
):
    """
    Cinematic zoom effect with smooth easing.
    
    Args:
        mobject: Object to zoom
        start_scale: Starting scale
        end_scale: Ending scale
        run_time: Duration
        rate_func: Rate function
    
    Returns:
        Animation
    """
    mobject.scale(start_scale)
    return mobject.animate(rate_func=rate_func, run_time=run_time).scale(end_scale / start_scale)
