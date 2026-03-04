"""
Spacing & Layout Utilities
==========================
Standardizes vertical and horizontal spacing throughout the video.
Ensures proper indexing and consistent message spacing.
"""

from typing import List, Tuple
import numpy as np
from manim import VGroup, UP, DOWN, LEFT, RIGHT, ORIGIN, smooth


# Standard spacing constants
STANDARD_VERTICAL_SPACING = 0.6
STANDARD_HORIZONTAL_SPACING = 0.5
TIGHT_VERTICAL_SPACING = 0.3
TIGHT_HORIZONTAL_SPACING = 0.3
LOOSE_VERTICAL_SPACING = 1.0
LOOSE_HORIZONTAL_SPACING = 0.8

# Title spacing
TITLE_SUBTITLE_SPACING = 0.6
TITLE_CONTENT_SPACING = 1.0

# Card spacing
CARD_VERTICAL_SPACING = 0.6
CARD_HORIZONTAL_SPACING = 0.6

# Message spacing
MESSAGE_VERTICAL_SPACING = 0.5
MESSAGE_HORIZONTAL_SPACING = 0.4


def standardize_vertical_spacing(
    mobjects: VGroup,
    spacing: float = STANDARD_VERTICAL_SPACING,
    alignment: str = "center"  # "center", "left", "right"
) -> VGroup:
    """
    Arrange mobjects with standardized vertical spacing.
    
    Args:
        mobjects: VGroup of mobjects to arrange
        spacing: Vertical spacing between elements
        alignment: Horizontal alignment
    
    Returns:
        VGroup with standardized spacing
    """
    # Map human-friendly alignment to Manim directions
    aligned_edge = None
    if alignment == "left":
        aligned_edge = LEFT
    elif alignment == "right":
        aligned_edge = RIGHT

    if aligned_edge is not None:
        mobjects.arrange(DOWN, buff=spacing, aligned_edge=aligned_edge)
    else:
        # Default: center alignment (no aligned_edge argument)
        mobjects.arrange(DOWN, buff=spacing)
    return mobjects


def standardize_horizontal_spacing(
    mobjects: VGroup,
    spacing: float = STANDARD_HORIZONTAL_SPACING,
    alignment: str = "center"  # "center", "top", "bottom"
) -> VGroup:
    """
    Arrange mobjects with standardized horizontal spacing.
    
    Args:
        mobjects: VGroup of mobjects to arrange
        spacing: Horizontal spacing between elements
        alignment: Vertical alignment
    
    Returns:
        VGroup with standardized spacing
    """
    # Map human-friendly alignment to Manim directions
    aligned_edge = None
    if alignment == "top":
        aligned_edge = UP
    elif alignment == "bottom":
        aligned_edge = DOWN

    if aligned_edge is not None:
        mobjects.arrange(RIGHT, buff=spacing, aligned_edge=aligned_edge)
    else:
        # Default: center alignment (no aligned_edge argument)
        mobjects.arrange(RIGHT, buff=spacing)
    return mobjects


def create_indexed_message_group(
    messages: List[str],
    start_index: int = 1,
    spacing: float = MESSAGE_VERTICAL_SPACING,
    font_size: int = 20,
    index_font_size: int = 16
) -> VGroup:
    """
    Create a group of messages with proper indexing.
    
    Args:
        messages: List of message strings
        start_index: Starting index number
        spacing: Spacing between messages
        font_size: Font size for messages
        index_font_size: Font size for index numbers
    
    Returns:
        VGroup with indexed messages
    """
    from manim import Text
    from utils.colors import CLEAN_WHITE, MUTED_WHITE
    
    indexed_messages = VGroup()
    
    for i, message in enumerate(messages):
        index_num = start_index + i
        index_text = Text(
            f"{index_num}.",
            font_size=index_font_size,
            color=MUTED_WHITE,
            weight="BOLD"
        )
        message_text = Text(
            message,
            font_size=font_size,
            color=CLEAN_WHITE
        )
        
        message_group = VGroup(index_text, message_text).arrange(RIGHT, buff=0.3)
        indexed_messages.add(message_group)
    
    indexed_messages.arrange(DOWN, buff=spacing, aligned_edge=LEFT)
    
    return indexed_messages


def create_sequential_message_animation(
    messages: VGroup,
    entrance_delay: float = 0.2,
    run_time_per_message: float = 1.0,
    rate_func=smooth
):
    """
    Create smooth sequential animation for messages.
    
    Args:
        messages: VGroup of message mobjects
        entrance_delay: Delay between each message
        run_time_per_message: Duration for each message animation
        rate_func: Rate function for animation
    
    Returns:
        LaggedStart animation
    """
    from manim import FadeIn, LaggedStart, UP
    
    animations = []
    for msg in messages:
        msg.set_opacity(0)
        animations.append(
            FadeIn(msg, shift=UP * 0.2, run_time=run_time_per_message, rate_func=rate_func)
        )
    
    return LaggedStart(*animations, lag_ratio=entrance_delay / run_time_per_message)


def ensure_proper_spacing(
    container: VGroup,
    min_spacing: float = STANDARD_VERTICAL_SPACING,
    max_spacing: float = LOOSE_VERTICAL_SPACING
) -> VGroup:
    """
    Ensure spacing between elements is within acceptable range.
    
    Args:
        container: VGroup containing elements
        min_spacing: Minimum allowed spacing
        max_spacing: Maximum allowed spacing
    
    Returns:
        VGroup with adjusted spacing
    """
    # This is a placeholder for more complex spacing logic
    # In practice, you'd analyze distances between elements
    # and adjust if they're outside the acceptable range
    return container


def create_grid_layout(
    mobjects: List,
    rows: int,
    cols: int,
    row_spacing: float = STANDARD_VERTICAL_SPACING,
    col_spacing: float = STANDARD_HORIZONTAL_SPACING
) -> VGroup:
    """
    Arrange mobjects in a grid layout with standardized spacing.
    
    Args:
        mobjects: List of mobjects to arrange
        rows: Number of rows
        cols: Number of columns
        row_spacing: Spacing between rows
        col_spacing: Spacing between columns
    
    Returns:
        VGroup arranged in grid
    """
    grid = VGroup(*mobjects)
    
    # Arrange in grid
    for row in range(rows):
        row_start = row * cols
        row_end = min(row_start + cols, len(mobjects))
        if row_start < len(mobjects):
            row_group = VGroup(*mobjects[row_start:row_end])
            row_group.arrange(RIGHT, buff=col_spacing)
            if row == 0:
                grid = row_group
            else:
                grid.add(row_group)
                grid.arrange(DOWN, buff=row_spacing, aligned_edge=LEFT)
    
    return grid
