"""
Text Container Management Utilities
====================================
Ensures all text fits within designated containers/bounds.
Automatically adjusts scaling and positioning.
"""

from typing import Tuple, Optional
import numpy as np
from manim import (
    Text, VGroup, RoundedRectangle, Rectangle,
    config, UP, DOWN, LEFT, RIGHT, ORIGIN
)
from utils.colors import *


def fit_text_in_container(
    text_obj,
    container_width: float,
    container_height: float,
    padding: float = 0.1,
    min_font_size: int = 12,
    max_font_size: int = 72,
):
    """
    Automatically scale text (or a VGroup wrapping text) to fit within a container.

    Handles both plain ``Text`` objects and compound ``VGroup`` objects that may
    be returned by helpers such as ``enhanced_text_glow`` or ``add_text_shadow``
    (which wrap the original text in a VGroup and therefore do **not** expose a
    ``font_size`` attribute directly).

    Args:
        text_obj: Text or VGroup object to fit.
        container_width: Width of the target container.
        container_height: Height of the target container.
        padding: Padding as a fraction of each dimension (default 0.1).
        min_font_size: Minimum effective font size; used for clamping when the
            object is a plain ``Text``.
        max_font_size: Maximum effective font size; used for clamping when the
            object is a plain ``Text``.

    Returns:
        The same object, scaled to fit the container.
    """
    # Calculate available space with padding
    available_width = container_width * (1 - 2 * padding)
    available_height = container_height * (1 - 2 * padding)

    # Get current text dimensions
    current_width = text_obj.width
    current_height = text_obj.height

    # Guard against degenerate dimensions
    if current_width <= 0 or current_height <= 0:
        return text_obj

    # Calculate scale factors for each dimension
    width_scale = available_width / current_width
    height_scale = available_height / current_height

    # Use the more restrictive scale so the object fits in *both* dimensions
    scale_factor = min(width_scale, height_scale)

    if hasattr(text_obj, "font_size"):
        # Plain Text object — use font-size-based clamping for fine control
        current_font_size = text_obj.font_size
        new_font_size = current_font_size * scale_factor
        # Clamp to the allowed font-size range
        new_font_size = max(min_font_size, min(max_font_size, new_font_size))
        final_scale = new_font_size / current_font_size
        text_obj.scale(final_scale)
    else:
        # VGroup or other compound object (e.g. from enhanced_text_glow /
        # add_text_shadow) — apply direct geometric scaling.
        # Only scale *down*; never enlarge compound objects via this helper.
        if scale_factor < 1.0:
            text_obj.scale(scale_factor)

    return text_obj


def create_text_with_background(
    text: str,
    font_size: int = 24,
    color=CLEAN_WHITE,
    bg_color=PANEL_BG,
    bg_opacity: float = 0.8,
    padding: float = 0.3,
    corner_radius: float = 0.2,
    weight: str = "NORMAL"
) -> VGroup:
    """
    Create text with a semi-transparent background for better readability.
    
    Args:
        text: Text content
        font_size: Font size
        color: Text color
        bg_color: Background color
        bg_opacity: Background opacity
        padding: Padding around text
        corner_radius: Corner radius for background
        weight: Font weight
    
    Returns:
        VGroup containing background and text
    """
    text_obj = Text(text, font_size=font_size, color=color, weight=weight)
    
    # Create background rectangle
    bg_width = text_obj.width + padding * 2
    bg_height = text_obj.height + padding * 2
    background = RoundedRectangle(
        width=bg_width,
        height=bg_height,
        corner_radius=corner_radius,
        fill_color=bg_color,
        fill_opacity=bg_opacity,
        stroke_width=0
    )
    
    # Center text on background
    text_obj.move_to(background.get_center())
    
    return VGroup(background, text_obj)


def ensure_text_in_bounds(
    text_obj: Text,
    bounds: Rectangle,
    padding: float = 0.1
) -> Text:
    """
    Ensure text object stays within specified bounds.
    Repositions if necessary.
    
    Args:
        text_obj: Text object to check
        bounds: Rectangle defining bounds
        padding: Padding from bounds edges
    
    Returns:
        Text object positioned within bounds
    """
    # Get text bounding box
    text_left = text_obj.get_left()[0]
    text_right = text_obj.get_right()[0]
    text_top = text_obj.get_top()[1]
    text_bottom = text_obj.get_bottom()[1]
    
    # Get bounds
    bounds_left = bounds.get_left()[0] + padding
    bounds_right = bounds.get_right()[0] - padding
    bounds_top = bounds.get_top()[1] - padding
    bounds_bottom = bounds.get_bottom()[1] + padding
    
    # Calculate required shifts
    shift_x = 0.0
    shift_y = 0.0
    
    if text_left < bounds_left:
        shift_x = bounds_left - text_left
    elif text_right > bounds_right:
        shift_x = bounds_right - text_right
    
    if text_top > bounds_top:
        shift_y = bounds_top - text_top
    elif text_bottom < bounds_bottom:
        shift_y = bounds_bottom - text_bottom
    
    # Apply shift
    if shift_x != 0 or shift_y != 0:
        text_obj.shift(np.array([shift_x, shift_y, 0]))
    
    return text_obj


def create_contained_text_group(
    texts: list,
    container: RoundedRectangle,
    spacing: float = 0.4,
    font_size: int = 24,
    color=CLEAN_WHITE,
    weight: str = "NORMAL",
    vertical: bool = True
) -> VGroup:
    """
    Create a group of text objects that fit within a container.
    
    Args:
        texts: List of text strings
        container: Container rectangle
        spacing: Spacing between text elements
        font_size: Base font size
        color: Text color
        weight: Font weight
        vertical: If True, arrange vertically; if False, horizontally
    
    Returns:
        VGroup of text objects fitted within container
    """
    text_objects = []
    for text_str in texts:
        text_obj = Text(text_str, font_size=font_size, color=color, weight=weight)
        text_objects.append(text_obj)
    
    # Arrange text objects
    if vertical:
        text_group = VGroup(*text_objects).arrange(DOWN, buff=spacing)
    else:
        text_group = VGroup(*text_objects).arrange(RIGHT, buff=spacing)
    
    # Fit within container
    container_width = container.width * 0.9  # 90% of container width
    container_height = container.height * 0.9  # 90% of container height
    
    # Scale if needed
    if text_group.width > container_width:
        scale_factor = container_width / text_group.width
        text_group.scale(scale_factor)
    
    if text_group.height > container_height:
        scale_factor = container_height / text_group.height
        text_group.scale(scale_factor)
    
    # Center in container
    text_group.move_to(container.get_center())
    
    return text_group
