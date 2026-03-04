"""
Image Frame Optimization Utilities
===================================
Automatically crop, scale, and reposition images to fit perfectly within frames.
Maintains aspect ratio while ensuring full frame coverage.
"""

from typing import Tuple, Optional
import numpy as np
from manim import ImageMobject, RoundedRectangle, Rectangle, config
from PIL import Image as PILImage
import os


def optimize_image_for_frame(
    image: ImageMobject,
    frame_width: float,
    frame_height: float,
    fit_mode: str = "cover"  # "cover", "contain", "fill"
) -> ImageMobject:
    """
    Optimize image to fit perfectly within frame.
    
    Args:
        image: ImageMobject to optimize
        frame_width: Target frame width
        frame_height: Target frame height
        fit_mode: 
            - "cover": Scale to cover entire frame (may crop)
            - "contain": Scale to fit entirely (may letterbox)
            - "fill": Stretch to fill (may distort)
    
    Returns:
        Optimized ImageMobject
    """
    # Get current image dimensions
    current_width = image.width
    current_height = image.height
    current_aspect = current_width / current_height if current_height > 0 else 1.0
    
    # Get frame aspect ratio
    frame_aspect = frame_width / frame_height
    
    if fit_mode == "cover":
        # Scale to cover entire frame (crop if necessary)
        if current_aspect > frame_aspect:
            # Image is wider - fit height, crop width
            scale = frame_height / current_height
        else:
            # Image is taller - fit width, crop height
            scale = frame_width / current_width
        image.scale(scale)
        
    elif fit_mode == "contain":
        # Scale to fit entirely (may letterbox)
        if current_aspect > frame_aspect:
            # Image is wider - fit width
            scale = frame_width / current_width
        else:
            # Image is taller - fit height
            scale = frame_height / current_height
        image.scale(scale)
        
    elif fit_mode == "fill":
        # Stretch to fill (may distort)
        scale_x = frame_width / current_width
        scale_y = frame_height / current_height
        image.stretch(scale_x, 0)
        image.stretch(scale_y, 1)
    
    return image


def crop_image_to_aspect_ratio(
    image_path: str,
    target_aspect: float,
    output_path: Optional[str] = None
) -> str:
    """
    Crop image file to target aspect ratio.
    
    Args:
        image_path: Path to input image
        target_aspect: Target aspect ratio (width/height)
        output_path: Optional output path (defaults to input path)
    
    Returns:
        Path to cropped image
    """
    if not os.path.exists(image_path):
        return image_path
    
    img = PILImage.open(image_path)
    width, height = img.size
    current_aspect = width / height
    
    if abs(current_aspect - target_aspect) < 0.01:
        # Already correct aspect ratio
        return image_path
    
    if current_aspect > target_aspect:
        # Image is wider - crop width
        new_width = int(height * target_aspect)
        left = (width - new_width) // 2
        img = img.crop((left, 0, left + new_width, height))
    else:
        # Image is taller - crop height
        new_height = int(width / target_aspect)
        top = (height - new_height) // 2
        img = img.crop((0, top, width, top + new_height))
    
    output = output_path or image_path
    img.save(output)
    return output


def center_image_in_frame(
    image: ImageMobject,
    frame_center: np.ndarray
) -> ImageMobject:
    """
    Center image within frame.
    
    Args:
        image: ImageMobject to center
        frame_center: Center point of frame
    
    Returns:
        Centered ImageMobject
    """
    image.move_to(frame_center)
    return image


def remove_letterboxing(
    image: ImageMobject,
    frame_width: float,
    frame_height: float
) -> ImageMobject:
    """
    Remove letterboxing/pillarboxing by scaling image to fill frame.
    Uses 'cover' mode to maintain aspect ratio.
    
    Args:
        image: ImageMobject to optimize
        frame_width: Frame width
        frame_height: Frame height
    
    Returns:
        ImageMobject without letterboxing
    """
    return optimize_image_for_frame(image, frame_width, frame_height, fit_mode="cover")


def smart_image_fit(
    image_path: str,
    frame: RoundedRectangle,
    fit_mode: str = "cover"
) -> ImageMobject:
    """
    Smart image fitting: load, optimize, and position image in frame.
    
    Args:
        image_path: Path to image file
        frame: Frame rectangle
        fit_mode: Fit mode ("cover", "contain", "fill")
    
    Returns:
        Optimized ImageMobject positioned in frame
    """
    if not os.path.exists(image_path):
        # Return placeholder if image doesn't exist
        from manim import Rectangle, DARK_GRAY
        placeholder = Rectangle(
            width=frame.width * 0.9,
            height=frame.height * 0.9,
            fill_color=DARK_GRAY,
            fill_opacity=0.5
        )
        placeholder.move_to(frame.get_center())
        return placeholder
    
    image = ImageMobject(image_path)
    
    # Optimize for frame
    image = optimize_image_for_frame(
        image,
        frame.width * 0.95,  # Slight margin
        frame.height * 0.95,
        fit_mode=fit_mode
    )
    
    # Center in frame
    image = center_image_in_frame(image, frame.get_center())
    
    return image
