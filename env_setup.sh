#!/usr/bin/env bash
# ═══════════════════════════════════════════════════════════════════
# DRP Demo — Environment Setup
# ═══════════════════════════════════════════════════════════════════
#
# Add this to your ~/.zshrc or run: source env_setup.sh
#

export PATH="/Users/user/Library/Python/3.9/bin:/usr/local/bin:$PATH"
export PKG_CONFIG_PATH="/usr/local/opt/ffmpeg/lib/pkgconfig:$PKG_CONFIG_PATH"

echo "✓ Environment configured for DRP Demo"
echo "  - Manim: $(python3 -m manim --version 2>/dev/null | head -1)"
echo "  - FFmpeg: $(ffmpeg -version 2>/dev/null | head -1 || echo 'not in PATH')"
