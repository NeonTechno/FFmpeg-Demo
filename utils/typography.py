"""
Typography Standardization
===========================
Standardizes font styles, sizes, kerning, and line spacing throughout the video.
"""

from manim import Text, VGroup, BLACK
from utils.colors import *

# Standard font sizes
FONT_SIZE_TITLE = 48
FONT_SIZE_SUBTITLE = 32
FONT_SIZE_HEADING = 28
FONT_SIZE_BODY = 22
FONT_SIZE_CAPTION = 18
FONT_SIZE_SMALL = 14

# Standard line spacing
LINE_SPACING_TIGHT = 1.2
LINE_SPACING_NORMAL = 1.4
LINE_SPACING_LOOSE = 1.6

# Standard font weights
WEIGHT_LIGHT = "LIGHT"
WEIGHT_NORMAL = "NORMAL"
WEIGHT_MEDIUM = "MEDIUM"
WEIGHT_BOLD = "BOLD"


def create_standardized_text(
    text: str,
    style: str = "body",  # "title", "subtitle", "heading", "body", "caption", "small"
    color=CLEAN_WHITE,
    weight: str = None,
    line_spacing: float = None
) -> Text:
    """
    Create text with standardized typography.
    
    Args:
        text: Text content
        style: Text style ("title", "subtitle", "heading", "body", "caption", "small")
        color: Text color
        weight: Font weight (overrides style default)
        line_spacing: Line spacing (overrides style default)
    
    Returns:
        Standardized Text object
    """
    # Style-based defaults
    style_configs = {
        "title": {
            "font_size": FONT_SIZE_TITLE,
            "weight": WEIGHT_BOLD,
            "line_spacing": LINE_SPACING_NORMAL
        },
        "subtitle": {
            "font_size": FONT_SIZE_SUBTITLE,
            "weight": WEIGHT_MEDIUM,
            "line_spacing": LINE_SPACING_NORMAL
        },
        "heading": {
            "font_size": FONT_SIZE_HEADING,
            "weight": WEIGHT_BOLD,
            "line_spacing": LINE_SPACING_NORMAL
        },
        "body": {
            "font_size": FONT_SIZE_BODY,
            "weight": WEIGHT_NORMAL,
            "line_spacing": LINE_SPACING_NORMAL
        },
        "caption": {
            "font_size": FONT_SIZE_CAPTION,
            "weight": WEIGHT_NORMAL,
            "line_spacing": LINE_SPACING_TIGHT
        },
        "small": {
            "font_size": FONT_SIZE_SMALL,
            "weight": WEIGHT_NORMAL,
            "line_spacing": LINE_SPACING_TIGHT
        }
    }
    
    config = style_configs.get(style, style_configs["body"])
    
    # Override with provided values
    font_size = config["font_size"]
    font_weight = weight or config["weight"]
    spacing = line_spacing or config["line_spacing"]
    
    return Text(
        text,
        font_size=font_size,
        color=color,
        weight=font_weight,
        line_spacing=spacing
    )


def improve_text_contrast(
    text_obj: Text,
    background_color=DARK_BG,
    min_contrast_ratio: float = 4.5
) -> Text:
    """
    Improve text contrast against background.
    Adjusts color if contrast is insufficient.
    
    Args:
        text_obj: Text object to adjust
        background_color: Background color
        min_contrast_ratio: Minimum contrast ratio (WCAG AA standard)
    
    Returns:
        Text object with improved contrast
    """
    # For now, ensure text uses high-contrast colors
    # In a full implementation, you'd calculate actual contrast ratios
    if text_obj.color == MUTED_WHITE:
        # Upgrade muted white to clean white for better contrast
        text_obj.set_color(CLEAN_WHITE)
    
    return text_obj


def add_text_shadow(
    text_obj: Text,
    shadow_color=BLACK,
    shadow_opacity: float = 0.5,
    shadow_offset: float = 0.05
) -> VGroup:
    """
    Add shadow to text for better readability.
    
    Args:
        text_obj: Text object
        shadow_color: Shadow color
        shadow_opacity: Shadow opacity
        shadow_offset: Shadow offset
    
    Returns:
        VGroup with shadow and text
    """
    import numpy as np
    
    shadow = text_obj.copy()
    shadow.set_color(shadow_color)
    shadow.set_opacity(shadow_opacity)
    shadow.shift(np.array([shadow_offset, -shadow_offset, 0]))
    
    return VGroup(shadow, text_obj)


def create_typography_hierarchy(
    title: str,
    subtitle: str = None,
    body: str = None,
    spacing: float = 0.6
) -> VGroup:
    """
    Create a typography hierarchy with title, subtitle, and body.
    
    Args:
        title: Title text
        subtitle: Optional subtitle text
        body: Optional body text
        spacing: Spacing between elements
    
    Returns:
        VGroup with typography hierarchy
    """
    title_obj = create_standardized_text(title, style="title", color=EMERALD)
    group = VGroup(title_obj)
    
    if subtitle:
        subtitle_obj = create_standardized_text(subtitle, style="subtitle", color=MUTED_WHITE)
        group.add(subtitle_obj)
        group.arrange(DOWN, buff=spacing)
    
    if body:
        body_obj = create_standardized_text(body, style="body", color=CLEAN_WHITE)
        group.add(body_obj)
        group.arrange(DOWN, buff=spacing)
    
    return group
