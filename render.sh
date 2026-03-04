#!/usr/bin/env bash
# ═══════════════════════════════════════════════════════════════════
# DRP Demo — Render & Post-Processing Pipeline
# ═══════════════════════════════════════════════════════════════════
#
# USAGE:
#   chmod +x render.sh
#   ./render.sh
#
# PREREQUISITES:
#   • Python 3.10+  with  manim  installed (pip install manim)
#   • FFmpeg  installed (brew install ffmpeg / apt install ffmpeg)
#   • (Optional) Place a soundtrack file at assets/soundtrack.mp3
#
# This script will:
#   1. Render the full DRPDemo scene with Manim (1080p)
#   2. Optionally render at 4K
#   3. Combine with soundtrack & add fade transitions via FFmpeg
#   4. Export YouTube-optimized files
# ═══════════════════════════════════════════════════════════════════

set -euo pipefail

# ── Environment setup ───────────────────────────────────────────
export PATH="/Users/user/Library/Python/3.9/bin:/usr/local/bin:$PATH"
export PKG_CONFIG_PATH="/usr/local/opt/ffmpeg/lib/pkgconfig:${PKG_CONFIG_PATH:-}"

# ── Configuration ────────────────────────────────────────────────
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
MEDIA_DIR="${PROJECT_DIR}/media/videos"
OUTPUT_DIR="${PROJECT_DIR}/output"
ASSETS_DIR="${PROJECT_DIR}/assets"
AUDIO_DIR="${PROJECT_DIR}/media/audio"
SOUNDTRACK="${AUDIO_DIR}/Aylex - Event (freetouse.com).mp3"   # Background music
NARRATION="${AUDIO_DIR}/ElevenLabs_2026-03-03T18_00_52_Rachel_pre_sp100_s50_sb75_se0_b_m2.mp3"  # Narration voice

mkdir -p "${OUTPUT_DIR}"

# ── Colors for terminal output ───────────────────────────────────
GREEN='\033[0;32m'
CYAN='\033[0;36m'
GOLD='\033[0;33m'
NC='\033[0m'

echo -e "${CYAN}═══════════════════════════════════════════════════${NC}"
echo -e "${GREEN}  DRP Demo — Render Pipeline${NC}"
echo -e "${CYAN}═══════════════════════════════════════════════════${NC}"

# ── Step 1: Render individual scenes (optional — for debugging) ──
render_individual_scenes() {
    echo -e "\n${GOLD}▸ Rendering individual scenes...${NC}"
    local scenes=(
        "scenes/intro.py IntroScene"
        "scenes/problem.py ProblemScene"
        "scenes/framework.py FrameworkScene"
        "scenes/proof_of_status.py ProofOfStatusScene"
        "scenes/tokens.py TokensScene"
        "scenes/real_world.py RealWorldScene"
        "scenes/vision.py VisionScene"
    )
    for entry in "${scenes[@]}"; do
        read -r file class <<< "$entry"
        echo -e "  ${CYAN}→ ${file} :: ${class}${NC}"
        cd "${PROJECT_DIR}"
        manim -qh "${file}" "${class}" --media_dir "${MEDIA_DIR}" 2>&1 | tail -1
    done
}

# ── Step 2: Render the full combined scene ───────────────────────
render_full_1080p() {
    echo -e "\n${GOLD}▸ Rendering full DRPDemo @ 1080p (60fps)...${NC}"
    cd "${PROJECT_DIR}"
    manim -qh main.py DRPDemo \
        --media_dir "${MEDIA_DIR}" \
        --fps 60 \
        -r 1920,1080
    echo -e "  ${GREEN}✓ 1080p render complete${NC}"
}

render_full_4k() {
    echo -e "\n${GOLD}▸ Rendering full DRPDemo @ 4K (60fps)...${NC}"
    cd "${PROJECT_DIR}"
    manim -qk main.py DRPDemo \
        --media_dir "${MEDIA_DIR}" \
        --fps 60 \
        -r 3840,2160
    echo -e "  ${GREEN}✓ 4K render complete${NC}"
}

# ── Step 3: Find the rendered video ──────────────────────────────
find_rendered_video() {
    local quality="$1"   # "1080p60" or "2160p60"
    find "${MEDIA_DIR}" -name "DRPDemo.mp4" -path "*${quality}*" | head -1
}

# ── Step 4: FFmpeg post-processing ───────────────────────────────
postprocess() {
    local input_video="$1"
    local resolution="$2"   # "1080p" or "4k"
    local output_file="${OUTPUT_DIR}/DRP_Demo_${resolution}.mp4"
    local temp_file="${OUTPUT_DIR}/_temp_${resolution}.mp4"

    if [[ -z "${input_video}" ]]; then
        echo -e "  ${GOLD}⚠  No rendered video found for ${resolution}. Skipping.${NC}"
        return
    fi

    echo -e "\n${GOLD}▸ FFmpeg post-processing (${resolution})...${NC}"

    # Get video duration for fade calculations
    local duration
    duration=$(ffprobe -v error -select_streams v:0 \
        -show_entries format=duration \
        -of default=noprint_wrappers=1:nokey=1 \
        "${input_video}" 2>/dev/null || echo "80")
    local fade_out_start
    fade_out_start=$(python3 -c "print(${duration} - 2)" 2>/dev/null || echo "78")

    # Determine audio files and create audio filter
    local audio_filter=""
    local audio_map=""
    local audio_inputs=()
    local input_count=1  # Start with video as input 0
    
    # Add narration if available (primary audio track)
    if [[ -f "${NARRATION}" ]]; then
        echo -e "  ${CYAN}🎤 Adding narration: ${NARRATION}${NC}"
        audio_inputs+=("-i" "${NARRATION}")
        input_count=$((input_count + 1))
        narration_input_idx=$((input_count - 1))
    fi
    
    # Add background music if available (secondary audio track)
    if [[ -f "${SOUNDTRACK}" ]]; then
        echo -e "  ${CYAN}♪ Adding background music: ${SOUNDTRACK}${NC}"
        audio_inputs+=("-i" "${SOUNDTRACK}")
        input_count=$((input_count + 1))
        music_input_idx=$((input_count - 1))
        
        # Get music duration for looping
        local music_duration="0"
        for ffprobe_path in "ffprobe" "/usr/local/bin/ffprobe" "/opt/homebrew/bin/ffprobe"; do
            if command -v "${ffprobe_path}" &> /dev/null || [ -f "${ffprobe_path}" ]; then
                music_duration=$("${ffprobe_path}" -v error -select_streams a:0 \
                    -show_entries format=duration \
                    -of default=noprint_wrappers=1:nokey=1 \
                    "${SOUNDTRACK}" 2>/dev/null || echo "0")
                [ "${music_duration}" != "0" ] && break
            fi
        done
        
        # Calculate loops needed
        local loops_needed=100
        if [ "$(echo "${music_duration} > 0" | bc -l 2>/dev/null || echo "0")" = "1" ]; then
            loops_needed=$(python3 -c "import math; print(int(math.ceil((${duration} + 10) / ${music_duration})))" 2>/dev/null || echo "10")
            echo -e "  ${CYAN}  → Music duration: ${music_duration}s, Video: ${duration}s${NC}"
            echo -e "  ${CYAN}  → Looping music ${loops_needed} times${NC}"
        fi
    fi
    
    # Build audio filter complex
    if [[ ${#audio_inputs[@]} -gt 0 ]]; then
        local fade_out_time
        fade_out_time=$(python3 -c "print(${duration} - 4)" 2>/dev/null || echo "76")
        local trim_duration
        trim_duration=$(python3 -c "print(${duration} + 5)" 2>/dev/null || echo "85")
        
        if [[ -f "${NARRATION}" ]] && [[ -f "${SOUNDTRACK}" ]]; then
            # Both narration and music: mix them with music at 30% volume
            echo -e "  ${CYAN}  → Mixing: narration at 100%, music at 30%${NC}"
            audio_filter="[${narration_input_idx}:a]volume=1.0[narr];[${music_input_idx}:a]aloop=loop=${loops_needed}:size=2e+09,atrim=0:${trim_duration},afade=t=in:st=0:d=3,afade=t=out:st=${fade_out_time}:d=4,volume=0.30[bgm];[narr][bgm]amix=inputs=2:duration=first:dropout_transition=2,alimiter=level_in=1:level_out=0.95:limit=0.9[aout]"
            audio_map="-map [aout]"
        elif [[ -f "${NARRATION}" ]]; then
            # Only narration
            echo -e "  ${CYAN}  → Using narration only${NC}"
            audio_filter="[${narration_input_idx}:a]volume=1.0,alimiter=level_in=1:level_out=0.95:limit=0.9[aout]"
            audio_map="-map [aout]"
        elif [[ -f "${SOUNDTRACK}" ]]; then
            # Only music
            echo -e "  ${CYAN}  → Using background music only at 30%${NC}"
            audio_filter="[${music_input_idx}:a]aloop=loop=${loops_needed}:size=2e+09,atrim=0:${trim_duration},afade=t=in:st=0:d=3,afade=t=out:st=${fade_out_time}:d=4,volume=0.30,alimiter=level_in=1:level_out=0.9:limit=0.8[aout]"
            audio_map="-map [aout]"
        fi
    else
        echo -e "  ${CYAN}ℹ  No audio files found — exporting video only${NC}"
        audio_map="-an"
    fi

    # ── Enhanced FFmpeg command ───────────────────────────────────────────
    # • Smooth fade-in  (first 2s) with ease curve
    # • Smooth fade-out (last 2.5s) with ease curve
    # • High-quality H.264 for YouTube (CRF 18 = near-lossless)
    # • yuv420p pixel format for broad compatibility
    # • Fast start for web streaming
    # • AAC audio at 192kbps (high quality)
    #
    if [[ -n "${audio_filter}" ]]; then
        ffmpeg -y \
            -i "${input_video}" \
            ${audio_inputs[@]} \
            -filter_complex "${audio_filter}" \
            -vf "fade=t=in:st=0:d=2,fade=t=out:st=${fade_out_start}:d=2.5" \
            -c:v libx264 \
            -preset slow \
            -crf 18 \
            -pix_fmt yuv420p \
            -movflags +faststart \
            -c:a aac -b:a 192k -ar 48000 \
            ${audio_map} \
            "${output_file}" \
            2>/dev/null
    else
        ffmpeg -y \
            -i "${input_video}" \
            -vf "fade=t=in:st=0:d=2,fade=t=out:st=${fade_out_start}:d=2.5" \
            -c:v libx264 \
            -preset slow \
            -crf 18 \
            -pix_fmt yuv420p \
            -movflags +faststart \
            ${audio_map} \
            "${output_file}" \
            2>/dev/null
    fi

    echo -e "  ${GREEN}✓ Exported: ${output_file}${NC}"
}

# ── YouTube-optimized high-bitrate export ────────────────────────
youtube_export() {
    local input_video="$1"
    local resolution="$2"
    local output_file="${OUTPUT_DIR}/DRP_Demo_${resolution}_YouTube.mp4"

    if [[ -z "${input_video}" ]]; then
        return
    fi

    echo -e "\n${GOLD}▸ YouTube-optimized export (${resolution})...${NC}"

    local bitrate="12M"
    local maxrate="15M"
    if [[ "${resolution}" == "4k" ]]; then
        bitrate="40M"
        maxrate="50M"
    fi

    local duration
    duration=$(ffprobe -v error -select_streams v:0 \
        -show_entries format=duration \
        -of default=noprint_wrappers=1:nokey=1 \
        "${input_video}" 2>/dev/null || echo "80")
    local fade_out_start
    fade_out_start=$(python3 -c "print(${duration} - 2.5)" 2>/dev/null || echo "77.5")

    # ── YouTube-optimized export ───────────────────────────────────────────
    # • High bitrate for maximum quality
    # • 2-pass encoding for optimal compression (if time permits)
    # • Smooth fade transitions
    # • Fast start for immediate playback
    #
    echo -e "  ${CYAN}  → Bitrate: ${bitrate} (max: ${maxrate})${NC}"
    
    ffmpeg -y \
        -i "${input_video}" \
        -vf "fade=t=in:st=0:d=2,fade=t=out:st=${fade_out_start}:d=2.5" \
        -c:v libx264 \
        -preset slow \
        -b:v "${bitrate}" \
        -maxrate "${maxrate}" \
        -bufsize "$(echo "${maxrate}" | sed 's/M//')M" \
        -pix_fmt yuv420p \
        -movflags +faststart \
        -an \
        "${output_file}" \
        2>/dev/null

    echo -e "  ${GREEN}✓ YouTube export: ${output_file}${NC}"
}

# ═══════════════════════════════════════════════════════════════════
# MAIN EXECUTION
# ═══════════════════════════════════════════════════════════════════

echo ""
echo -e "${CYAN}Step 1/4${NC} — Rendering 1080p..."
render_full_1080p

echo ""
echo -e "${CYAN}Step 2/4${NC} — Post-processing 1080p..."
VIDEO_1080=$(find_rendered_video "1080p60")
postprocess "${VIDEO_1080}" "1080p"
youtube_export "${VIDEO_1080}" "1080p"

echo ""
echo -e "${CYAN}Step 3/4${NC} — Rendering 4K..."
render_full_4k

echo ""
echo -e "${CYAN}Step 4/4${NC} — Post-processing 4K..."
VIDEO_4K=$(find_rendered_video "2160p60")
postprocess "${VIDEO_4K}" "4k"
youtube_export "${VIDEO_4K}" "4k"

echo ""
echo -e "${CYAN}═══════════════════════════════════════════════════${NC}"
echo -e "${GREEN}  ✓ All renders complete!${NC}"
echo -e "${CYAN}═══════════════════════════════════════════════════${NC}"
echo ""
echo -e "  Output files:"
ls -lh "${OUTPUT_DIR}"/*.mp4 2>/dev/null || echo "  (no files found)"
echo ""
echo -e "  ${GOLD}Tip:${NC} Audio files should be at:"
echo -e "       Background: ${SOUNDTRACK}"
echo -e "       Narration:  ${NARRATION}"
echo -e "  Re-run this script to embed audio."
echo ""
