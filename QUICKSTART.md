# DRP Demo — Quick Start Guide

## ✅ Dependencies Installed

All required dependencies have been installed:
- **Manim Community Edition** v0.19.0
- **FFmpeg** (via Homebrew)
- **Python packages**: av, Pillow, numpy, scipy, and all Manim dependencies

## 🚀 How to Render

### Option 1: Using Python module (Recommended)
```bash
cd drp_video
export PATH="/Users/user/Library/Python/3.9/bin:/usr/local/bin:$PATH"
python3 -m manim -pqh main.py DRPDemo
```

### Option 2: Using render script
```bash
cd drp_video
export PATH="/Users/user/Library/Python/3.9/bin:/usr/local/bin:$PATH"
./render.sh
```

### Option 3: Add to your shell profile
Add this to your `~/.zshrc`:
```bash
export PATH="/Users/user/Library/Python/3.9/bin:/usr/local/bin:$PATH"
export PKG_CONFIG_PATH="/usr/local/opt/ffmpeg/lib/pkgconfig:$PKG_CONFIG_PATH"
```

Then you can use `manim` directly:
```bash
manim -pqh main.py DRPDemo
```

## 📁 Output Location

Rendered videos will be saved to:
- `media/videos/main/1080p60/DRPDemo.mp4` (1080p)
- `media/videos/main/2160p60/DRPDemo.mp4` (4K, if using `-qk`)

## 🎬 Render Quality Flags

- `-p` = Preview (opens video when done)
- `-q` = Quality: `l` (low), `m` (medium), `h` (high), `k` (4K)
- `-qh` = High quality (1080p)
- `-qk` = 4K quality (2160p)

## 🎵 Adding Background Music

1. Place your soundtrack file at: `assets/soundtrack.mp3`
2. Run `./render.sh` — it will automatically mix audio

## ⚠️ Notes

- **screeninfo** (optional dependency) failed to install but Manim works without it
- FFmpeg warning from pydub is harmless — Manim uses its own FFmpeg integration
- First render may take 10-20 minutes depending on your system

## 🐛 Troubleshooting

If you get "command not found: manim":
```bash
export PATH="/Users/user/Library/Python/3.9/bin:$PATH"
```

If FFmpeg is not found:
```bash
export PATH="/usr/local/bin:$PATH"
```
