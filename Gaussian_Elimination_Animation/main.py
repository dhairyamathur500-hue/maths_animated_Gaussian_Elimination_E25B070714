#!/usr/bin/env python3
"""
================================================================================
M3 LINEAR ALGEBRA INTERNAL ASSESSMENT: GAUSSIAN ELIMINATION
Automated Pipeline Driver: Rendering, Concatenation, and Quality Assurance
================================================================================
Author: Linear Algebra Educational Video Production
Target Platform: macOS Apple Silicon / Linux (Python 3.10+, Manim CE v0.18+)
Output: 1920x1080 @ 60fps Full HD Educational Animation
"""

import os
import sys
import subprocess
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCENES_DIR = BASE_DIR / "scenes"
OUTPUT_DIR = BASE_DIR / "final_video.mp4"

SCENE_MODULES = [
    ("scenes/Scene1_Hook.py", "Scene1Hook", "Scene 1: Real-World Hook & Problem Statement"),
    ("scenes/Scene2_Intro.py", "Scene2Intro", "Scene 2: Augmented Matrices & Elementary Row Operations"),
    ("scenes/Scene3_3D_Planes.py", "Scene3Planes", "Scene 3: Geometric Intuition in R³"),
    ("scenes/Scene4_Worked_Example.py", "Scene4WorkedExample", "Scene 4: Step-by-Step Gaussian Elimination"),
    ("scenes/Scene5_Interpretation.py", "Scene5Interpretation", "Scene 5: Verification & Geometric Intersection"),
    ("scenes/Scene6_Summary.py", "Scene6Summary", "Scene 6: Summary, Takeaways & Academic References"),
]

def render_scene(script_rel: str, class_name: str, desc: str, quality_flag: str = "-qh") -> bool:
    """Render a single scene using Manim Community Edition."""
    script_path = BASE_DIR / script_rel
    print(f"\n[INFO] Starting render for {desc} ({class_name})...")
    start = time.time()
    
    cmd = [
        "manim", quality_flag, "-r", "1920,1080",
        str(script_path), class_name
    ]
    
    res = subprocess.run(cmd, cwd=str(BASE_DIR.parent))
    elapsed = time.time() - start
    
    if res.returncode == 0:
        print(f"[SUCCESS] {class_name} rendered in {elapsed:.1f}s")
        return True
    else:
        print(f"[ERROR] Failed to render {class_name} (code {res.returncode})")
        return False

def assemble_final_video() -> bool:
    """Concatenate all rendered scenes into a single audioless MP4."""
    concat_list_file = BASE_DIR / "concat_list_silent.txt"
    rendered_clips = [
        "media/videos/Scene1_Hook/1080p60/Scene1Hook.mp4",
        "media/videos/Scene2_Intro/1080p60/Scene2Intro.mp4",
        "media/videos/Scene3_3D_Planes/1080p60/Scene3Planes.mp4",
        "media/videos/Scene4_Worked_Example/1080p60/Scene4WorkedExample.mp4",
        "media/videos/Scene5_Interpretation/1080p60/Scene5Interpretation.mp4",
        "media/videos/Scene6_Summary/1080p60/Scene6Summary.mp4"
    ]
    
    with open(concat_list_file, "w") as f:
        for clip in rendered_clips:
            full_path = BASE_DIR.parent / clip
            if not full_path.exists():
                print(f"[ERROR] Clip not found: {full_path}")
                return False
            f.write(f"file '{full_path}'\n")
            
    print(f"\n[INFO] Concatenating scenes into {OUTPUT_DIR}...")
    cmd = [
        "ffmpeg", "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_list_file),
        "-c", "copy", "-an", str(OUTPUT_DIR)
    ]
    
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print(f"[SUCCESS] Final video successfully assembled at {OUTPUT_DIR}")
        return True
    return False

def main():
    print("=" * 70)
    print("GAUSSIAN ELIMINATION EDUCATIONAL ANIMATION — PIPELINE")
    print("=" * 70)
    
    for script_rel, class_name, desc in SCENE_MODULES:
        ok = render_scene(script_rel, class_name, desc)
        if not ok:
            print(f"[ABORT] Rendering failed at {class_name}")
            sys.exit(1)
            
    ok = assemble_final_video()
    if not ok:
        print("[ABORT] Final video assembly failed.")
        sys.exit(1)
        
    print("\n[ALL DONE] Full animation rendered and assembled successfully.")

if __name__ == "__main__":
    main()
