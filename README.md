# storytelling-ai-suite
# 🎬 Storytelling AI Suite (Images + Video)
Generate cinematic **images** (Stable Diffusion 1.5), convert them to **short video clips** (Stable Video Diffusion), and **assemble** into one MP4 — all in Google Colab.

## ▶️ Open in Colab
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/storytelling-ai-suite/blob/main/notebooks/storytelling_suite.ipynb)

## Quick Steps
1) Open in Colab → Runtime → Change runtime type → **GPU** (T4 ok) → Save  
2) In the notebook: choose **MODE** = `images`, `svd`, `assemble`, or `all`  
3) Set **ASPECT** and **TOTAL_SCENES** (or use `prompts/story_prompts.txt`)  
4) Run All → Download the final ZIP from the last cell

## Output Folders
- `outputs/images/scene_#.png`
- `outputs/thumbnails/thumb_scene_#.jpg` (1280×720)
- `outputs/clips/scene_#.mp4` (SVD)
- `outputs/final/story.mp4` (assembled)
