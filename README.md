# AI Scene Consistency Cookbook (`3D-First Storyboards & Shotlist Validator`)

[![Online Tool](https://img.shields.io/badge/Online%20Tool-LockScene-111111)](https://lockscene.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Practical templates, 180° reverse-shot continuity guidelines, and a zero-dependency Python shotlist validator for keeping **backgrounds, lighting, and spatial geometry consistent** across multi-angle AI storyboards and AI video workflows (**Kling, Google Veo, Runway, Sora, Seedance, Jimeng / 即梦**).

> **中文说明**：本仓库整理了 AI 短剧 / AI 漫剧「先 3D 建景再出 2K 图」的**场景一致性生图**工作流模板、180° 正反打分镜 JSON 规范，以及零依赖 Python 连续性校验脚本；在线 3D 沙盘工具见 [LockScene 中文站](https://lockscene.com/zh)。

---

## Why 2D Prompts Fail on 180° Reverse Shots

Standard 2D image and video generators sample pixels without a persistent 3D floor plan. Rotating the camera past 90° (such as dialogue **shot-reverse-shot** coverage) causes walls, windows, furniture, and lighting direction to mutate.

### The 3D-First "Lock-Then-Animate" Pipeline

1. **Build an editable 3D stage first**: Convert a prompt, reference image, or multi-location script into a persistent 3D stage ([LockScene](https://lockscene.com)).
2. **Frame every camera angle for free**: Orbit 360°, switch `24mm–85mm` cinema primes, and verify 180° reverse sightlines before rendering ([AI Camera Angle Generator](https://lockscene.com/ai-camera-angle-generator)).
3. **Render 2K consistent master frames**: Export native `2560×1440` stills (`16:9`, `9:16`, `21:9`, `4:3`, `3:4`, `1:1`) locked by a 360° master plate ([Official 3D & 2K Examples](https://lockscene.com/examples)).
4. **Animate in your I2V model**: Feed matching start/end frames into Kling, Veo, Runway, Seedance, or Jimeng ([AI Video Scene Workflow](https://lockscene.com/workflows/ai-video-scenes)).

---

## Repository Contents

- `scripts/check_shot_continuity.py` — Zero-dependency Python validator checking `stage_id` consistency, unique shot IDs, cinema focal-length whitelist, and valid `[0, 360)` yaw angles.
- `examples/cliff_gallery_shotlist.json` — Dual-floor 180° reverse-shot & low-angle coverage template (`16:9`).
- `examples/anime_town_shotlist.json` — Multi-scene anime coastal town shotlist (`classroom` + `station`).

---

## Quick Start: Validate Your Shotlist

```bash
python scripts/check_shot_continuity.py examples/cliff_gallery_shotlist.json
python scripts/check_shot_continuity.py examples/anime_town_shotlist.json
```

---

## Related Online Resources

- **LockScene Home (EN)**: https://lockscene.com
- **LockScene 中文站（场景一致性生图）**: https://lockscene.com/zh
- **AI Camera Angle Generator**: https://lockscene.com/ai-camera-angle-generator
- **Consistent Background AI**: https://lockscene.com/consistent-background-ai
- **3D & 2K Multi-Angle Examples**: https://lockscene.com/examples
