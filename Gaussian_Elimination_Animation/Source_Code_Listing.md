# M3 Linear Algebra Internal Assessment: Gaussian Elimination Animation
## Complete Project Source Code Listing & Technical Documentation

**Course:** M3 Linear Algebra  
**Framework:** Python 3 Community Edition (Manim CE v0.22.1) + FFmpeg  
**Resolution:** 1920×1080 Full HD (16:9) @ 60 FPS  
**Target Page Count:** ~8 to 10 Printed Pages (~1,100 Lines of Code)  

---

### Table of Contents
1. Section 1: Shared Theme & Custom Mobjects Engine (`scenes/glass_theme.py`)
2. Section 2: Scene 1 — Hook & Coupled Systems Problem Statement (`scenes/Scene1_Hook.py`)
3. Section 3: Scene 2 — Augmented Matrices & Row Operations (`scenes/Scene2_Intro.py`)
4. Section 4: Scene 3 — 3D Geometric Intuition in R³ (`scenes/Scene3_3D_Planes.py`)
5. Section 5: Scene 4 — Step-by-Step Worked Example & Elimination (`scenes/Scene4_Worked_Example.py`)
6. Section 6: Scene 5 — Verification & Algebraic Interpretation (`scenes/Scene5_Interpretation.py`)
7. Section 7: Scene 6 — Summary, Core Takeaways & Credits (`scenes/Scene6_Summary.py`)
8. Section 8: Automation Pipeline & Execution Driver (`main.py`)
9. Section 9: Academic References & Text Citations (`references.md`)
10. Section 10: Environment Dependencies & Specification (`requirements.txt`)

---

## Section 1: Shared Theme & Custom Mobjects Engine
**File Path:** `Gaussian_Elimination_Animation/scenes/glass_theme.py` | **Lines:** 107 | **Language:** Python

```python
from manim import *
import numpy as np
import os

# Color Palette inspired by the reference image
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG_IMAGE_PATH = os.path.join(BASE_DIR, "assets", "theme_reference.jpg")

# Colors
COLOR_NAVY_DARK = "#0a0e11"       # Primary text / high contrast
COLOR_SLATE = "#252525"           # Body text / formulas
COLOR_MUTED = "#090d10"           # Subtitles / secondary notes
COLOR_ROYAL_BLUE = "#0c0d11"      # Primary accent / Pivot 1 / Brand
COLOR_CYAN = "#0284C7"            # Secondary accent
COLOR_VIOLET = "#7C3AED"          # Accent 2 / Pivot 2 / Row 2
COLOR_EMERALD = "#059669"         # Success / Pivot 3 / Verified
COLOR_PINK = "#DB2777"            # Operation highlight
COLOR_CARD_FILL = "#FFFFFF"       # Frosted glass card fill
COLOR_CARD_STROKE = "#FFFFFF"     # Frosted glass card stroke
COLOR_CARD_OPACITY = 0.82
COLOR_STROKE_OPACITY = 0.90

FONT_NAME = "Helvetica"

def get_glass_background():
    bg = ImageMobject(BG_IMAGE_PATH)
    bg.stretch_to_fit_width(config.frame_width)
    bg.stretch_to_fit_height(config.frame_height)
    return bg

def create_glass_card(width, height, corner_radius=0.25, fill_opacity=COLOR_CARD_OPACITY, stroke_opacity=COLOR_STROKE_OPACITY, stroke_color=COLOR_CARD_STROKE):
    # Frosted glass container
    card = RoundedRectangle(
        corner_radius=corner_radius,
        width=width,
        height=height,
        fill_color=COLOR_CARD_FILL,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=2.0,
        stroke_opacity=stroke_opacity
    )
    return card

def create_pill(text, bg_color="#EFF6FF", border_color="#BFDBFE", text_color="#1D4ED8", font_size=16):
    txt = Text(text, font=FONT_NAME, font_size=font_size, color=text_color, weight=BOLD)
    w = txt.width + 0.4
    h = txt.height + 0.22
    bg = RoundedRectangle(corner_radius=h/2, width=w, height=h, fill_color=bg_color, fill_opacity=0.95, stroke_color=border_color, stroke_width=1.2)
    pill = VGroup(bg, txt)
    return pill

def create_header(title_text, subtitle_text="M3 LINEAR ALGEBRA ASSESSMENT • GAUSSIAN ELIMINATION"):
    pill = create_pill(subtitle_text, bg_color="#EFF6FF", border_color="#DBEAFE", text_color=COLOR_ROYAL_BLUE, font_size=13)
    pill.to_edge(UP, buff=0.35).to_edge(LEFT, buff=0.8)
    
    title = Text(title_text, font=FONT_NAME, font_size=28, color=COLOR_NAVY_DARK, weight=BOLD)
    title.next_to(pill, DOWN, aligned_edge=LEFT, buff=0.15)
    
    header_group = VGroup(pill, title)
    return header_group

def create_matrix_mobject(matrix_data, brackets=True, col_widths=None, h_buff=0.8, v_buff=0.55, font_size=24, text_color=COLOR_SLATE):
    """
    matrix_data: 2D list of strings, e.g.
    [['1', '1', '1', '|', '6'],
     ['2', '-1', '1', '|', '3'],
     ['1', '2', '-1', '|', '2']]
    """
    rows = len(matrix_data)
    cols = len(matrix_data[0])
    
    entry_mobjects = []
    for r in range(rows):
        row_mob = []
        for c in range(cols):
            val = str(matrix_data[r][c])
            if val == '|':
                # Vertical divider
                t = Line(UP*0.3, DOWN*0.3, stroke_color="#94A3B8", stroke_width=1.5)
            else:
                t = Text(val, font=FONT_NAME, font_size=font_size, color=text_color, weight=BOLD)
            row_mob.append(t)
        entry_mobjects.append(row_mob)
        
    # Arrange in a grid
    grid = VGroup()
    for r in range(rows):
        row_group = VGroup(*entry_mobjects[r])
        row_group.arrange(RIGHT, buff=h_buff)
        grid.add(row_group)
    grid.arrange(DOWN, buff=v_buff)
    
    if brackets:
        # Custom elegant brackets
        h = grid.height + 0.4
        bracket_l = Text("[", font=FONT_NAME, font_size=int(font_size * 2.2), color=COLOR_ROYAL_BLUE, weight=LIGHT)
        bracket_l.stretch_to_fit_height(h)
        bracket_l.next_to(grid, LEFT, buff=0.15)
        
        bracket_r = Text("]", font=FONT_NAME, font_size=int(font_size * 2.2), color=COLOR_ROYAL_BLUE, weight=LIGHT)
        bracket_r.stretch_to_fit_height(h)
        bracket_r.next_to(grid, RIGHT, buff=0.15)
        
        return VGroup(bracket_l, grid, bracket_r)
    return grid
```

---

## Section 2: Scene 1 — Hook & Coupled Systems Problem Statement
**File Path:** `Gaussian_Elimination_Animation/scenes/Scene1_Hook.py` | **Lines:** 141 | **Language:** Python

```python
from manim import *
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.glass_theme import (
    get_glass_background, create_glass_card, create_pill, create_header,
    COLOR_NAVY_DARK, COLOR_SLATE, COLOR_MUTED, COLOR_ROYAL_BLUE,
    COLOR_VIOLET, COLOR_EMERALD, COLOR_PINK, FONT_NAME
)

class Scene1Hook(Scene):
    def construct(self):
        # 1. Background
        bg = get_glass_background()
        self.add(bg)
        
        # 2. Header
        header = create_header("The Hook: Coupled Systems in Robotics", "SCENE 01 / 06 • MOTIVATION & PROBLEM STATEMENT")
        self.play(FadeIn(header, shift=DOWN*0.3), run_time=1.2)
        
        # Total duration target: ~51.2 seconds
        # 0s - 13s: Introduce 3 variables in robotics cell
        card_w, card_h = 3.6, 2.6
        y_pos = 1.0
        
        # 3 Variable Cards matching the metric cards in reference image
        # Card 1: x
        card1 = create_glass_card(card_w, card_h)
        pill1 = create_pill("VARIABLE X", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=12)
        pill1.next_to(card1.get_top(), DOWN, buff=0.25)
        title1 = Text("Milling Time", font=FONT_NAME, font_size=20, color=COLOR_NAVY_DARK, weight=BOLD)
        title1.next_to(pill1, DOWN, buff=0.15)
        desc1 = Text("x hours/unit\nSub-assembly precision", font=FONT_NAME, font_size=14, color=COLOR_MUTED)
        desc1.next_to(title1, DOWN, buff=0.15)
        badge1 = create_pill("Telemetry: Active", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        badge1.next_to(desc1, DOWN, buff=0.2)
        group1 = VGroup(card1, pill1, title1, desc1, badge1).move_to(LEFT*4.2 + UP*y_pos)
        
        # Card 2: y
        card2 = create_glass_card(card_w, card_h)
        pill2 = create_pill("VARIABLE Y", bg_color="#F5F3FF", border_color="#DDD6FE", text_color=COLOR_VIOLET, font_size=12)
        pill2.next_to(card2.get_top(), DOWN, buff=0.25)
        title2 = Text("Robotic Assembly", font=FONT_NAME, font_size=20, color=COLOR_NAVY_DARK, weight=BOLD)
        title2.next_to(pill2, DOWN, buff=0.15)
        desc2 = Text("y hours/unit\nMulti-axis synchronization", font=FONT_NAME, font_size=14, color=COLOR_MUTED)
        desc2.next_to(title2, DOWN, buff=0.15)
        badge2 = create_pill("Sensor: Calibrated", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        badge2.next_to(desc2, DOWN, buff=0.2)
        group2 = VGroup(card2, pill2, title2, desc2, badge2).move_to(UP*y_pos)
        
        # Card 3: z
        card3 = create_glass_card(card_w, card_h)
        pill3 = create_pill("VARIABLE Z", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=12)
        pill3.next_to(card3.get_top(), DOWN, buff=0.25)
        title3 = Text("Quality Inspection", font=FONT_NAME, font_size=20, color=COLOR_NAVY_DARK, weight=BOLD)
        title3.next_to(pill3, DOWN, buff=0.15)
        desc3 = Text("z hours/unit\nOptical laser verification", font=FONT_NAME, font_size=14, color=COLOR_MUTED)
        desc3.next_to(title3, DOWN, buff=0.15)
        badge3 = create_pill("Optical: Locked", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        badge3.next_to(desc3, DOWN, buff=0.2)
        group3 = VGroup(card3, pill3, title3, desc3, badge3).move_to(RIGHT*4.2 + UP*y_pos)
        
        self.play(
            LaggedStart(
                FadeIn(group1, shift=UP*0.4),
                FadeIn(group2, shift=UP*0.4),
                FadeIn(group3, shift=UP*0.4),
                lag_ratio=0.3
            ),
            run_time=2.5
        )
        self.wait(8.0) # ~11.7s total
        
        # 13s - 26s: Equations Card
        eq_card = create_glass_card(12.0, 2.5)
        eq_pill = create_pill("PRODUCTION CONSTRAINTS • 3 COUPLED LINEAR EQUATIONS", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=12)
        eq_pill.next_to(eq_card.get_top(), DOWN, buff=0.2)
        
        eq1 = Text("Equation 1:   x  +   y  +   z  =  6   (Total Cell Energy Limit)", font=FONT_NAME, font_size=19, color=COLOR_SLATE, weight=BOLD)
        eq2 = Text("Equation 2:  2x  -   y  +   z  =  3   (Motor Torque Equilibrium)", font=FONT_NAME, font_size=19, color=COLOR_SLATE, weight=BOLD)
        eq3 = Text("Equation 3:   x  +  2y  -   z  =  2   (Inspection Bandwidth)", font=FONT_NAME, font_size=19, color=COLOR_SLATE, weight=BOLD)
        
        eq_group = VGroup(eq1, eq2, eq3).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        eq_group.next_to(eq_pill, DOWN, buff=0.22)
        
        eq_container = VGroup(eq_card, eq_pill, eq_group).move_to(DOWN*1.8)
        
        self.play(FadeIn(eq_container, shift=UP*0.5), run_time=1.8)
        self.wait(10.0) # ~23.5s total
        
        # 26s - 39s: Shift and contrast substitution failure
        self.play(
            group1.animate.scale(0.85).to_edge(LEFT, buff=0.5).shift(UP*0.8),
            group2.animate.scale(0.85).shift(UP*1.2),
            group3.animate.scale(0.85).to_edge(RIGHT, buff=0.5).shift(UP*0.8),
            eq_container.animate.scale(0.85).to_edge(LEFT, buff=0.5).shift(DOWN*0.8),
            run_time=1.5
        )
        
        # Challenge Card: The limits of manual substitution
        chal_card = create_glass_card(5.5, 3.2)
        chal_pill = create_pill("THE BOTTLENECK OF MANUAL ALGEBRA", bg_color="#FFF1F2", border_color="#FECDD3", text_color=COLOR_PINK, font_size=12)
        chal_pill.next_to(chal_card.get_top(), DOWN, buff=0.22)
        
        chal_t1 = Text("• High school substitution works for 2 equations.", font=FONT_NAME, font_size=14, color=COLOR_NAVY_DARK)
        chal_t2 = Text("• For 3, 4, or N variables, substitution spirals:", font=FONT_NAME, font_size=14, color=COLOR_NAVY_DARK)
        chal_t3 = Text("   - Nested, unwieldy fraction expressions", font=FONT_NAME, font_size=13, color=COLOR_MUTED)
        chal_t4 = Text("   - High risk of sign and algebraic errors", font=FONT_NAME, font_size=13, color=COLOR_MUTED)
        chal_t5 = Text("   - Non-scalable for computer algorithms", font=FONT_NAME, font_size=13, color=COLOR_MUTED)
        
        chal_points = VGroup(chal_t1, chal_t2, chal_t3, chal_t4, chal_t5).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        chal_points.next_to(chal_pill, DOWN, buff=0.2)
        
        chal_group = VGroup(chal_card, chal_pill, chal_points).to_edge(RIGHT, buff=0.6).shift(DOWN*0.8)
        
        self.play(FadeIn(chal_group, shift=LEFT*0.4), run_time=1.5)
        self.wait(10.0) # ~36.5s total
        
        # 39s - 51.2s: The Resolution: Gaussian Elimination
        sol_card = create_glass_card(12.5, 2.0)
        sol_pill = create_pill("THE SYSTEMATIC SOLUTION", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=13)
        sol_pill.next_to(sol_card.get_top(), DOWN, buff=0.2)
        
        sol_text = Text("GAUSSIAN ELIMINATION", font=FONT_NAME, font_size=32, color=COLOR_ROYAL_BLUE, weight=BOLD)
        sol_text.next_to(sol_pill, DOWN, buff=0.15)
        sol_sub = Text("Algorithmic Matrix Reduction • Invariant Solution Spaces • Reversible Transformations", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        sol_sub.next_to(sol_text, DOWN, buff=0.12)
        
        sol_group = VGroup(sol_card, sol_pill, sol_text, sol_sub).move_to(ORIGIN)
        
        # Fade out cluttered cards, bring in the grand hero card
        self.play(
            FadeOut(group1), FadeOut(group2), FadeOut(group3),
            FadeOut(eq_container), FadeOut(chal_group),
            FadeIn(sol_group, scale=1.05),
            run_time=2.0
        )
        self.wait(12.5) # Total duration reaches ~51.2s
```

---

## Section 3: Scene 2 — Augmented Matrices & Row Operations
**File Path:** `Gaussian_Elimination_Animation/scenes/Scene2_Intro.py` | **Lines:** 154 | **Language:** Python

```python
from manim import *
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.glass_theme import (
    get_glass_background, create_glass_card, create_pill, create_header,
    create_matrix_mobject, COLOR_NAVY_DARK, COLOR_SLATE, COLOR_MUTED,
    COLOR_ROYAL_BLUE, COLOR_VIOLET, COLOR_EMERALD, COLOR_PINK, FONT_NAME
)

class Scene2Intro(Scene):
    def construct(self):
        # 1. Background
        bg = get_glass_background()
        self.add(bg)
        
        # 2. Header
        header = create_header("Gaussian Elimination: Mathematical Foundations", "SCENE 02 / 06 • MATRICES, PIVOTS & ROW OPERATIONS")
        self.play(FadeIn(header, shift=DOWN*0.3), run_time=1.2)
        
        # Target duration: ~48.53 seconds
        
        # 0s - 12s: Gauss Tribute & Definition Card
        card_l = create_glass_card(6.0, 4.6)
        pill_l = create_pill("THE ALGORITHM & HISTORICAL ORIGIN", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=12)
        pill_l.next_to(card_l.get_top(), DOWN, buff=0.25)
        
        t_gauss = Text("Carl Friedrich Gauss", font=FONT_NAME, font_size=22, color=COLOR_NAVY_DARK, weight=BOLD)
        t_gauss.next_to(pill_l, DOWN, buff=0.2)
        
        sub_gauss = Text("1777 – 1855 • Princeps Mathematicorum", font=FONT_NAME, font_size=13, color=COLOR_MUTED)
        sub_gauss.next_to(t_gauss, DOWN, buff=0.1)
        
        desc_l1 = Text("• Systematic algorithmic technique", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        desc_l2 = Text("• Eliminates variables methodically", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        desc_l3 = Text("• Converts systems to triangular form", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        desc_l4 = Text("• Scales from 3x3 to millions of nodes", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        
        pts_l = VGroup(desc_l1, desc_l2, desc_l3, desc_l4).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        pts_l.next_to(sub_gauss, DOWN, buff=0.25)
        
        group_l = VGroup(card_l, pill_l, t_gauss, sub_gauss, pts_l).move_to(LEFT*3.5 + DOWN*0.2)
        
        # Right card: Augmented Matrix Structure
        card_r = create_glass_card(6.2, 4.6)
        pill_r = create_pill("THE AUGMENTED MATRIX FORM [ A | b ]", bg_color="#F5F3FF", border_color="#DDD6FE", text_color=COLOR_VIOLET, font_size=12)
        pill_r.next_to(card_r.get_top(), DOWN, buff=0.25)
        
        lbl_system = Text("Linear System Representation:", font=FONT_NAME, font_size=15, color=COLOR_NAVY_DARK, weight=BOLD)
        lbl_system.next_to(pill_r, DOWN, buff=0.2)
        
        # Display sample augmented matrix
        mat_data = [
            ["a11", "a12", "a13", "|", "b1"],
            ["a21", "a22", "a23", "|", "b2"],
            ["a31", "a32", "a33", "|", "b3"]
        ]
        sample_mat = create_matrix_mobject(mat_data, h_buff=0.7, v_buff=0.45, font_size=18, text_color=COLOR_SLATE)
        sample_mat.next_to(lbl_system, DOWN, buff=0.25)
        
        lbl_annot = Text("A : Coefficient Matrix       |       b : Constant Vector", font=FONT_NAME, font_size=12, color=COLOR_MUTED)
        lbl_annot.next_to(sample_mat, DOWN, buff=0.25)
        
        group_r = VGroup(card_r, pill_r, lbl_system, sample_mat, lbl_annot).move_to(RIGHT*3.5 + DOWN*0.2)
        
        self.play(FadeIn(group_l, shift=RIGHT*0.3), FadeIn(group_r, shift=LEFT*0.3), run_time=2.0)
        self.wait(10.0) # ~13.2s
        
        # 12s - 24s: Explain Row Echelon Form & Pivots
        self.play(
            FadeOut(group_l),
            group_r.animate.move_to(LEFT*3.5 + DOWN*0.2),
            run_time=1.2
        )
        
        # New Right Card: Row Echelon Form definition
        card_ref = create_glass_card(6.2, 4.6)
        pill_ref = create_pill("TARGET: ROW ECHELON FORM (REF)", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=12)
        pill_ref.next_to(card_ref.get_top(), DOWN, buff=0.25)
        
        ref_mat_data = [
            ["1", "*", "*", "|", "*"],
            ["0", "1", "*", "|", "*"],
            ["0", "0", "1", "|", "*"]
        ]
        ref_mat = create_matrix_mobject(ref_mat_data, h_buff=0.8, v_buff=0.45, font_size=20, text_color=COLOR_NAVY_DARK)
        ref_mat.next_to(pill_ref, DOWN, buff=0.3)
        
        ref_note1 = Text("• Leading entry in each non-zero row is 1 (Pivot)", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        ref_note2 = Text("• Each pivot lies strictly to the right of above pivot", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        ref_note3 = Text("• All entries below each pivot are strictly zero", font=FONT_NAME, font_size=13, color=COLOR_EMERALD, weight=BOLD)
        ref_notes = VGroup(ref_note1, ref_note2, ref_note3).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        ref_notes.next_to(ref_mat, DOWN, buff=0.3)
        
        group_ref = VGroup(card_ref, pill_ref, ref_mat, ref_notes).move_to(RIGHT*3.5 + DOWN*0.2)
        
        self.play(FadeIn(group_ref, shift=UP*0.4), run_time=1.5)
        self.wait(10.0) # ~25.9s
        
        # 24s - 48.5s: The Three Elementary Row Operations
        self.play(FadeOut(group_r), FadeOut(group_ref), run_time=1.2)
        
        ero_card = create_glass_card(12.5, 4.6)
        ero_pill = create_pill("THE 3 ELEMENTARY ROW OPERATIONS (EROs)", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=13)
        ero_pill.next_to(ero_card.get_top(), DOWN, buff=0.25)
        
        # 3 ERO Cards
        ero_w, ero_h = 3.7, 2.8
        
        # ERO 1
        c_e1 = create_glass_card(ero_w, ero_h)
        p_e1 = create_pill("OPERATION 1", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=11)
        p_e1.next_to(c_e1.get_top(), DOWN, buff=0.2)
        t_e1 = Text("Row Interchange", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        t_e1.next_to(p_e1, DOWN, buff=0.15)
        sym_e1 = Text("Ri  <--->  Rj", font=FONT_NAME, font_size=18, color=COLOR_ROYAL_BLUE, weight=BOLD)
        sym_e1.next_to(t_e1, DOWN, buff=0.15)
        d_e1 = Text("Swap the positions of\nany two rows.", font=FONT_NAME, font_size=12, color=COLOR_MUTED)
        d_e1.next_to(sym_e1, DOWN, buff=0.15)
        g_e1 = VGroup(c_e1, p_e1, t_e1, sym_e1, d_e1).move_to(LEFT*4.0 + DOWN*0.35)
        
        # ERO 2
        c_e2 = create_glass_card(ero_w, ero_h)
        p_e2 = create_pill("OPERATION 2", bg_color="#F5F3FF", border_color="#DDD6FE", text_color=COLOR_VIOLET, font_size=11)
        p_e2.next_to(c_e2.get_top(), DOWN, buff=0.2)
        t_e2 = Text("Scalar Scaling", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        t_e2.next_to(p_e2, DOWN, buff=0.15)
        sym_e2 = Text("Ri  --->  k * Ri   (k != 0)", font=FONT_NAME, font_size=16, color=COLOR_VIOLET, weight=BOLD)
        sym_e2.next_to(t_e2, DOWN, buff=0.15)
        d_e2 = Text("Multiply all entries of\na row by a non-zero scalar.", font=FONT_NAME, font_size=12, color=COLOR_MUTED)
        d_e2.next_to(sym_e2, DOWN, buff=0.15)
        g_e2 = VGroup(c_e2, p_e2, t_e2, sym_e2, d_e2).move_to(DOWN*0.35)
        
        # ERO 3
        c_e3 = create_glass_card(ero_w, ero_h)
        p_e3 = create_pill("OPERATION 3", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        p_e3.next_to(c_e3.get_top(), DOWN, buff=0.2)
        t_e3 = Text("Row Replacement", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        t_e3.next_to(p_e3, DOWN, buff=0.15)
        sym_e3 = Text("Ri  --->  Ri + k * Rj", font=FONT_NAME, font_size=16, color=COLOR_EMERALD, weight=BOLD)
        sym_e3.next_to(t_e3, DOWN, buff=0.15)
        d_e3 = Text("Add a scalar multiple of\none row to another row.", font=FONT_NAME, font_size=12, color=COLOR_MUTED)
        d_e3.next_to(sym_e3, DOWN, buff=0.15)
        g_e3 = VGroup(c_e3, p_e3, t_e3, sym_e3, d_e3).move_to(RIGHT*4.0 + DOWN*0.35)
        
        bottom_badge = create_pill("CORE THEOREM: ELEMENTARY ROW OPERATIONS STRICTLY PRESERVE THE SOLUTION SET", bg_color="#EFF6FF", border_color="#DBEAFE", text_color=COLOR_ROYAL_BLUE, font_size=12)
        bottom_badge.next_to(ero_card.get_bottom(), UP, buff=0.25)
        
        ero_total = VGroup(ero_card, ero_pill, g_e1, g_e2, g_e3, bottom_badge).move_to(DOWN*0.2)
        
        self.play(FadeIn(ero_total, scale=0.96), run_time=2.0)
        self.wait(18.0) # Total duration reaches ~48.5s
```

---

## Section 4: Scene 3 — 3D Geometric Intuition in R³
**File Path:** `Gaussian_Elimination_Animation/scenes/Scene3_3D_Planes.py` | **Lines:** 126 | **Language:** Python

```python
from manim import *
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.glass_theme import (
    COLOR_NAVY_DARK, COLOR_SLATE, COLOR_MUTED,
    COLOR_ROYAL_BLUE, COLOR_VIOLET, COLOR_EMERALD, COLOR_PINK, FONT_NAME
)

class Scene3Planes(ThreeDScene):
    def construct(self):
        # Set light background for 3D scene matching reference image
        self.camera.background_color = "#EBF0FA"
        
        # 3D Camera initial angle
        self.set_camera_orientation(phi=70 * DEGREES, theta=-55 * DEGREES)
        
        # Fixed 2D Overlay Header
        pill_sub = Text("SCENE 03 / 06 • GEOMETRIC INTERPRETATION IN R³", font=FONT_NAME, font_size=13, color=COLOR_ROYAL_BLUE, weight=BOLD)
        title = Text("Geometric Intuition: Intersecting Planes in 3D", font=FONT_NAME, font_size=24, color=COLOR_NAVY_DARK, weight=BOLD)
        header_group = VGroup(pill_sub, title).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        header_group.to_edge(UP, buff=0.4).to_edge(LEFT, buff=0.8)
        self.add_fixed_in_frame_mobjects(header_group)
        
        # 3D Axes
        axes = ThreeDAxes(
            x_range=[-1, 5, 1],
            y_range=[-1, 5, 1],
            z_range=[-1, 5, 1],
            x_length=6.0,
            y_length=6.0,
            z_length=5.0,
            axis_config={"color": "#64748B", "stroke_width": 2.0}
        ).shift(DOWN*0.5 + LEFT*0.5)
        
        x_lbl = axes.get_x_axis_label(Text("X", font=FONT_NAME, font_size=16, color=COLOR_NAVY_DARK))
        y_lbl = axes.get_y_axis_label(Text("Y", font=FONT_NAME, font_size=16, color=COLOR_NAVY_DARK))
        z_lbl = axes.get_z_axis_label(Text("Z", font=FONT_NAME, font_size=16, color=COLOR_NAVY_DARK))
        
        self.play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl), FadeIn(z_lbl), run_time=1.8)
        
        # Plane 1: x + y + z = 6  =>  z = 6 - x - y
        plane1 = Surface(
            lambda u, v: axes.c2p(u, v, 6 - u - v),
            u_range=[0, 3],
            v_range=[0, 3],
            resolution=(12, 12),
            fill_color="#3B82F6",
            fill_opacity=0.55,
            stroke_color="#2563EB",
            stroke_width=1.0
        )
        
        # Plane 2: 2x - y + z = 3  =>  z = 3 - 2x + y
        plane2 = Surface(
            lambda u, v: axes.c2p(u, v, 3 - 2*u + v),
            u_range=[0, 3],
            v_range=[0, 3],
            resolution=(12, 12),
            fill_color="#8B5CF6",
            fill_opacity=0.55,
            stroke_color="#7C3AED",
            stroke_width=1.0
        )
        
        # Plane 3: x + 2y - z = 2  =>  z = x + 2y - 2
        plane3 = Surface(
            lambda u, v: axes.c2p(u, v, u + 2*v - 2),
            u_range=[0, 3],
            v_range=[0, 3],
            resolution=(12, 12),
            fill_color="#10B981",
            fill_opacity=0.55,
            stroke_color="#059669",
            stroke_width=1.0
        )
        
        # Legends / Info card as fixed 2D overlay
        legend_card = RoundedRectangle(
            corner_radius=0.2, width=4.2, height=3.2,
            fill_color="#FFFFFF", fill_opacity=0.88,
            stroke_color="#FFFFFF", stroke_width=2.0
        ).to_edge(RIGHT, buff=0.6).shift(UP*0.5)
        
        leg_t = Text("System Equations", font=FONT_NAME, font_size=15, color=COLOR_NAVY_DARK, weight=BOLD)
        leg1 = Text("• Plane 1:  x + y + z = 6", font=FONT_NAME, font_size=13, color="#2563EB", weight=BOLD)
        leg2 = Text("• Plane 2:  2x - y + z = 3", font=FONT_NAME, font_size=13, color="#7C3AED", weight=BOLD)
        leg3 = Text("• Plane 3:  x + 2y - z = 2", font=FONT_NAME, font_size=13, color="#059669", weight=BOLD)
        leg_sol = Text("Intersection: Point (1, 2, 3)", font=FONT_NAME, font_size=14, color=COLOR_PINK, weight=BOLD)
        
        leg_content = VGroup(leg_t, leg1, leg2, leg3, leg_sol).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        leg_content.move_to(legend_card.get_center())
        
        leg_group = VGroup(legend_card, leg_content)
        self.add_fixed_in_frame_mobjects(leg_group)
        
        # 0s - 10s: Plane 1 appears
        self.play(FadeIn(plane1), run_time=2.0)
        self.wait(7.0) # ~10.8s
        
        # 10s - 19s: Plane 2 appears and intersection line
        # Intersection line of Plane 1 & 2:
        # x + y + z = 6  and  2x - y + z = 3
        # Subtracting: -x + 2y = 3 => x = 2y - 3
        # When y=2: x=1, z=3 -> point (1, 2, 3)
        # When y=1: x=-1, z=6
        p_start = axes.c2p(-0.5, 1.25, 5.25)
        p_end = axes.c2p(2.5, 2.75, 0.75)
        inter_line = Line3D(start=p_start, end=p_end, color="#F59E0B", thickness=0.035)
        
        self.play(FadeIn(plane2), Create(inter_line), run_time=2.0)
        self.wait(6.0) # ~18.8s
        
        # 19s - 30s: Plane 3 slices through, pinpointing (1, 2, 3)
        pt_coords = axes.c2p(1, 2, 3)
        sol_dot = Sphere(center=pt_coords, radius=0.12, color=COLOR_PINK)
        
        self.play(FadeIn(plane3), FadeIn(sol_dot, scale=1.5), run_time=2.5)
        self.wait(7.0) # ~28.3s
        
        # 30s - 42.6s: Smooth camera orbit around the intersection point
        self.begin_ambient_camera_rotation(rate=0.18)
        self.wait(14.0) # Reaches ~42.6s total
        self.stop_ambient_camera_rotation()
```

---

## Section 5: Scene 4 — Step-by-Step Worked Example & Elimination
**File Path:** `Gaussian_Elimination_Animation/scenes/Scene4_Worked_Example.py` | **Lines:** 225 | **Language:** Python

```python
from manim import *
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.glass_theme import (
    get_glass_background, create_glass_card, create_pill, create_header,
    create_matrix_mobject, COLOR_NAVY_DARK, COLOR_SLATE, COLOR_MUTED,
    COLOR_ROYAL_BLUE, COLOR_VIOLET, COLOR_EMERALD, COLOR_PINK, FONT_NAME
)

class Scene4WorkedExample(Scene):
    def construct(self):
        # 1. Background
        bg = get_glass_background()
        self.add(bg)
        
        # 2. Header
        header = create_header("Worked Example: Step-by-Step Row Reduction", "SCENE 04 / 06 • NUMERICAL EXECUTION & BACK-SUBSTITUTION")
        self.play(FadeIn(header, shift=DOWN*0.3), run_time=1.0)
        
        # Target duration: ~120.6 seconds
        
        # Matrix Glass Card (Left side)
        mat_card = create_glass_card(6.2, 4.8)
        mat_pill = create_pill("CURRENT AUGMENTED MATRIX", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=12)
        mat_pill.next_to(mat_card.get_top(), DOWN, buff=0.25)
        
        # Initial matrix data
        m0_data = [
            ["1", " 1", " 1", "|", "6"],
            ["2", "-1", " 1", "|", "3"],
            ["1", " 2", "-1", "|", "2"]
        ]
        m0 = create_matrix_mobject(m0_data, font_size=22, text_color=COLOR_NAVY_DARK)
        m0.next_to(mat_pill, DOWN, buff=0.45)
        
        piv_label = Text("Pivot 1: (Row 1, Col 1) = 1", font=FONT_NAME, font_size=13, color=COLOR_ROYAL_BLUE, weight=BOLD)
        piv_label.next_to(m0, DOWN, buff=0.35)
        
        mat_group = VGroup(mat_card, mat_pill, m0, piv_label).move_to(LEFT*3.5 + DOWN*0.2)
        
        # Right Side: Operation & Calculation Card
        calc_card = create_glass_card(6.4, 4.8)
        calc_pill = create_pill("ELEMENTARY ROW OPERATION", bg_color="#FFF1F2", border_color="#FECDD3", text_color=COLOR_PINK, font_size=12)
        calc_pill.next_to(calc_card.get_top(), DOWN, buff=0.25)
        
        op0_title = Text("Initial System of Equations", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        op0_title.next_to(calc_pill, DOWN, buff=0.25)
        
        eq_l1 = Text("Row 1:   x  +   y  +   z  =  6", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        eq_l2 = Text("Row 2:  2x  -   y  +   z  =  3", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        eq_l3 = Text("Row 3:   x  +  2y  -   z  =  2", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        eq_lines = VGroup(eq_l1, eq_l2, eq_l3).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        eq_lines.next_to(op0_title, DOWN, buff=0.35)
        
        goal_text = Text("Goal: Eliminate entries below Pivot 1 (x-column)", font=FONT_NAME, font_size=13, color=COLOR_MUTED)
        goal_text.next_to(eq_lines, DOWN, buff=0.3)
        
        calc_content = VGroup(op0_title, eq_lines, goal_text)
        calc_group = VGroup(calc_card, calc_pill, calc_content).move_to(RIGHT*3.5 + DOWN*0.2)
        
        # 0s - 14s: Initial Matrix presentation
        self.play(FadeIn(mat_group, shift=RIGHT*0.3), FadeIn(calc_group, shift=LEFT*0.3), run_time=1.5)
        self.wait(12.5) # ~14.0s
        
        # 14s - 36s: Operation 1: R2 -> R2 - 2*R1
        op1_pill = create_pill("STEP 1: ROW OPERATION", bg_color="#FFF1F2", border_color="#FECDD3", text_color=COLOR_PINK, font_size=12)
        op1_pill.next_to(calc_card.get_top(), DOWN, buff=0.25)
        op1_title = Text("R₂  --->  R₂  -  2 · R₁", font=FONT_NAME, font_size=20, color=COLOR_PINK, weight=BOLD)
        op1_title.next_to(op1_pill, DOWN, buff=0.2)
        
        c1_1 = Text("Entry (2,1):  2 - 2(1)   =  0", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c1_2 = Text("Entry (2,2): -1 - 2(1)   = -3", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c1_3 = Text("Entry (2,3):  1 - 2(1)   = -1", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c1_4 = Text("Constant:     3 - 2(6)   = -9", font=FONT_NAME, font_size=15, color=COLOR_ROYAL_BLUE, weight=BOLD)
        res1 = Text("New R₂:  [ 0   -3   -1  |  -9 ]", font=FONT_NAME, font_size=15, color=COLOR_NAVY_DARK, weight=BOLD)
        
        c1_lines = VGroup(c1_1, c1_2, c1_3, c1_4, res1).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        c1_lines.next_to(op1_title, DOWN, buff=0.25)
        new_calc1 = VGroup(op1_pill, op1_title, c1_lines)
        
        m1_data = [
            ["1", " 1", " 1", "|", " 6"],
            ["0", "-3", "-1", "|", "-9"],
            ["1", " 2", "-1", "|", " 2"]
        ]
        m1 = create_matrix_mobject(m1_data, font_size=22, text_color=COLOR_NAVY_DARK)
        m1.next_to(mat_pill, DOWN, buff=0.45)
        
        self.play(
            Transform(calc_pill, op1_pill),
            Transform(calc_content, VGroup(op1_title, c1_lines)),
            Transform(m0, m1),
            run_time=2.0
        )
        self.wait(20.0) # ~36.0s
        
        # 36s - 55s: Operation 2: R3 -> R3 - R1
        op2_pill = create_pill("STEP 2: ROW OPERATION", bg_color="#FFF1F2", border_color="#FECDD3", text_color=COLOR_PINK, font_size=12)
        op2_pill.next_to(calc_card.get_top(), DOWN, buff=0.25)
        op2_title = Text("R₃  --->  R₃  -  R₁", font=FONT_NAME, font_size=20, color=COLOR_PINK, weight=BOLD)
        op2_title.next_to(op2_pill, DOWN, buff=0.2)
        
        c2_1 = Text("Entry (3,1):  1 - 1      =  0", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c2_2 = Text("Entry (3,2):  2 - 1      =  1", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c2_3 = Text("Entry (3,3): -1 - 1      = -2", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c2_4 = Text("Constant:     2 - 6      = -4", font=FONT_NAME, font_size=15, color=COLOR_ROYAL_BLUE, weight=BOLD)
        res2 = Text("New R₃:  [ 0    1   -2  |  -4 ]", font=FONT_NAME, font_size=15, color=COLOR_NAVY_DARK, weight=BOLD)
        
        c2_lines = VGroup(c2_1, c2_2, c2_3, c2_4, res2).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        c2_lines.next_to(op2_title, DOWN, buff=0.25)
        
        m2_data = [
            ["1", " 1", " 1", "|", " 6"],
            ["0", "-3", "-1", "|", "-9"],
            ["0", " 1", "-2", "|", "-4"]
        ]
        m2 = create_matrix_mobject(m2_data, font_size=22, text_color=COLOR_NAVY_DARK)
        m2.next_to(mat_pill, DOWN, buff=0.45)
        
        piv_label2 = Text("Col 1 Cleared: [ 0, 0 ] below Pivot 1", font=FONT_NAME, font_size=13, color=COLOR_EMERALD, weight=BOLD)
        piv_label2.next_to(m2, DOWN, buff=0.35)
        
        self.play(
            Transform(calc_pill, op2_pill),
            Transform(calc_content, VGroup(op2_title, c2_lines)),
            Transform(m0, m2),
            Transform(piv_label, piv_label2),
            run_time=2.0
        )
        self.wait(17.0) # ~55.0s
        
        # 55s - 72s: Step 3: Scale R2 -> -1/3 * R2
        op3_pill = create_pill("STEP 3: NORMALIZE PIVOT 2", bg_color="#F5F3FF", border_color="#DDD6FE", text_color=COLOR_VIOLET, font_size=12)
        op3_pill.next_to(calc_card.get_top(), DOWN, buff=0.25)
        op3_title = Text("R₂  --->  -(1/3) · R₂", font=FONT_NAME, font_size=20, color=COLOR_VIOLET, weight=BOLD)
        op3_title.next_to(op3_pill, DOWN, buff=0.2)
        
        c3_1 = Text("Entry (2,2): -3 · (-1/3) =  1", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c3_2 = Text("Entry (2,3): -1 · (-1/3) =  1/3", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c3_3 = Text("Constant:    -9 · (-1/3) =  3", font=FONT_NAME, font_size=15, color=COLOR_ROYAL_BLUE, weight=BOLD)
        res3 = Text("New R₂:  [ 0    1   1/3  |   3 ]", font=FONT_NAME, font_size=15, color=COLOR_NAVY_DARK, weight=BOLD)
        note3 = Text("Pivot 2 is now normalized to 1", font=FONT_NAME, font_size=13, color=COLOR_VIOLET)
        
        c3_lines = VGroup(c3_1, c3_2, c3_3, res3, note3).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        c3_lines.next_to(op3_title, DOWN, buff=0.25)
        
        m3_data = [
            ["1", "1", " 1  ", "|", "6"],
            ["0", "1", " 1/3", "|", "3"],
            ["0", "1", "-2  ", "|", "-4"]
        ]
        m3 = create_matrix_mobject(m3_data, font_size=21, text_color=COLOR_NAVY_DARK)
        m3.next_to(mat_pill, DOWN, buff=0.45)
        
        piv_label3 = Text("Pivot 2: (Row 2, Col 2) = 1", font=FONT_NAME, font_size=13, color=COLOR_VIOLET, weight=BOLD)
        piv_label3.next_to(m3, DOWN, buff=0.35)
        
        self.play(
            Transform(calc_pill, op3_pill),
            Transform(calc_content, VGroup(op3_title, c3_lines)),
            Transform(m0, m3),
            Transform(piv_label, piv_label3),
            run_time=2.0
        )
        self.wait(15.0) # ~72.0s
        
        # 72s - 92s: Step 4: R3 -> R3 - R2 and Normalize Pivot 3
        op4_pill = create_pill("STEP 4: ELIMINATE BELOW PIVOT 2", bg_color="#FFF1F2", border_color="#FECDD3", text_color=COLOR_PINK, font_size=12)
        op4_pill.next_to(calc_card.get_top(), DOWN, buff=0.25)
        op4_title = Text("R₃  --->  R₃  -  R₂", font=FONT_NAME, font_size=20, color=COLOR_PINK, weight=BOLD)
        op4_title.next_to(op4_pill, DOWN, buff=0.2)
        
        c4_1 = Text("Entry (3,2):  1 - 1       =  0", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c4_2 = Text("Entry (3,3): -2 - 1/3     = -7/3", font=FONT_NAME, font_size=15, color=COLOR_SLATE)
        c4_3 = Text("Constant:    -4 - 3       = -7", font=FONT_NAME, font_size=15, color=COLOR_ROYAL_BLUE, weight=BOLD)
        scale_txt = Text("Then: R₃  --->  -(3/7) · R₃", font=FONT_NAME, font_size=17, color=COLOR_EMERALD, weight=BOLD)
        res4 = Text("Final R₃: [ 0    0    1  |   3 ]", font=FONT_NAME, font_size=15, color=COLOR_NAVY_DARK, weight=BOLD)
        
        c4_lines = VGroup(c4_1, c4_2, c4_3, scale_txt, res4).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        c4_lines.next_to(op4_title, DOWN, buff=0.2)
        
        m4_data = [
            ["1", "1", " 1  ", "|", "6"],
            ["0", "1", " 1/3", "|", "3"],
            ["0", "0", " 1  ", "|", "3"]
        ]
        m4 = create_matrix_mobject(m4_data, font_size=21, text_color=COLOR_NAVY_DARK)
        m4.next_to(mat_pill, DOWN, buff=0.45)
        
        piv_label4 = Text("ROW ECHELON FORM ACHIEVED!", font=FONT_NAME, font_size=13, color=COLOR_EMERALD, weight=BOLD)
        piv_label4.next_to(m4, DOWN, buff=0.35)
        
        self.play(
            Transform(calc_pill, op4_pill),
            Transform(calc_content, VGroup(op4_title, c4_lines)),
            Transform(m0, m4),
            Transform(piv_label, piv_label4),
            run_time=2.0
        )
        self.wait(18.0) # ~92.0s
        
        # 92s - 120.6s: Back-Substitution
        bs_pill = create_pill("STEP 5: BACK-SUBSTITUTION", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=12)
        bs_pill.next_to(calc_card.get_top(), DOWN, buff=0.25)
        bs_title = Text("Unwinding the Triangular System", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        bs_title.next_to(bs_pill, DOWN, buff=0.2)
        
        b1 = Text("From Row 3:  z = 3", font=FONT_NAME, font_size=16, color=COLOR_EMERALD, weight=BOLD)
        b2 = Text("From Row 2:  y + (1/3)(3) = 3  =>  y = 2", font=FONT_NAME, font_size=16, color=COLOR_VIOLET, weight=BOLD)
        b3 = Text("From Row 1:  x + 2 + 3 = 6     =>  x = 1", font=FONT_NAME, font_size=16, color=COLOR_ROYAL_BLUE, weight=BOLD)
        
        sol_badge = create_pill("UNIQUE SOLUTION:  x = 1,  y = 2,  z = 3", bg_color="#ECFDF5", border_color="#10B981", text_color=COLOR_EMERALD, font_size=14)
        
        bs_lines = VGroup(b1, b2, b3, sol_badge).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        bs_lines.next_to(bs_title, DOWN, buff=0.25)
        
        self.play(
            Transform(calc_pill, bs_pill),
            Transform(calc_content, VGroup(bs_title, bs_lines)),
            run_time=2.0
        )
        self.wait(26.6) # Total reaches ~120.6s
```

---

## Section 6: Scene 5 — Verification & Algebraic Interpretation
**File Path:** `Gaussian_Elimination_Animation/scenes/Scene5_Interpretation.py` | **Lines:** 109 | **Language:** Python

```python
from manim import *
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.glass_theme import (
    get_glass_background, create_glass_card, create_pill, create_header,
    COLOR_NAVY_DARK, COLOR_SLATE, COLOR_MUTED, COLOR_ROYAL_BLUE,
    COLOR_VIOLET, COLOR_EMERALD, COLOR_PINK, FONT_NAME
)

class Scene5Interpretation(Scene):
    def construct(self):
        # 1. Background
        bg = get_glass_background()
        self.add(bg)
        
        # 2. Header
        header = create_header("Interpretation: Verification & Geometric Unity", "SCENE 05 / 06 • ALGEBRAIC PROOF & SPATIAL INTERSECTION")
        self.play(FadeIn(header, shift=DOWN*0.3), run_time=1.0)
        
        # Target duration: ~49.06s
        # 0s - 16s: Grand Solution Banner & Verification Setup
        top_card = create_glass_card(12.5, 1.8)
        top_pill = create_pill("CONFIRMED SOLUTION VECTOR", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=12)
        top_pill.next_to(top_card.get_top(), DOWN, buff=0.2)
        
        sol_vec_text = Text("[ x ,  y ,  z ]ᵀ  =  [ 1 ,  2 ,  3 ]ᵀ", font=FONT_NAME, font_size=24, color=COLOR_NAVY_DARK, weight=BOLD)
        sol_vec_text.next_to(top_pill, DOWN, buff=0.15)
        
        top_group = VGroup(top_card, top_pill, sol_vec_text).move_to(UP*2.0)
        self.play(FadeIn(top_group, shift=DOWN*0.3), run_time=1.5)
        self.wait(13.5) # ~16.0s
        
        # 16s - 34s: 3 Verification Cards (Left / Middle / Right)
        card_w, card_h = 3.8, 3.4
        y_c = -0.8
        
        # Check 1
        c1 = create_glass_card(card_w, card_h)
        p1 = create_pill("EQUATION 1", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=11)
        p1.next_to(c1.get_top(), DOWN, buff=0.2)
        eq1_orig = Text("x + y + z = 6", font=FONT_NAME, font_size=16, color=COLOR_NAVY_DARK, weight=BOLD)
        eq1_orig.next_to(p1, DOWN, buff=0.15)
        sub1 = Text("Substitute values:\n(1) + (2) + (3)\n= 6", font=FONT_NAME, font_size=14, color=COLOR_SLATE)
        sub1.next_to(eq1_orig, DOWN, buff=0.15)
        v1 = create_pill("6 = 6  (IDENTITY)", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        v1.next_to(sub1, DOWN, buff=0.2)
        g1 = VGroup(c1, p1, eq1_orig, sub1, v1).move_to(LEFT*4.2 + UP*y_c)
        
        # Check 2
        c2 = create_glass_card(card_w, card_h)
        p2 = create_pill("EQUATION 2", bg_color="#F5F3FF", border_color="#DDD6FE", text_color=COLOR_VIOLET, font_size=11)
        p2.next_to(c2.get_top(), DOWN, buff=0.2)
        eq2_orig = Text("2x - y + z = 3", font=FONT_NAME, font_size=16, color=COLOR_NAVY_DARK, weight=BOLD)
        eq2_orig.next_to(p2, DOWN, buff=0.15)
        sub2 = Text("Substitute values:\n2(1) - (2) + (3)\n= 2 - 2 + 3 = 3", font=FONT_NAME, font_size=14, color=COLOR_SLATE)
        sub2.next_to(eq2_orig, DOWN, buff=0.15)
        v2 = create_pill("3 = 3  (IDENTITY)", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        v2.next_to(sub2, DOWN, buff=0.2)
        g2 = VGroup(c2, p2, eq2_orig, sub2, v2).move_to(UP*y_c)
        
        # Check 3
        c3 = create_glass_card(card_w, card_h)
        p3 = create_pill("EQUATION 3", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        p3.next_to(c3.get_top(), DOWN, buff=0.2)
        eq3_orig = Text("x + 2y - z = 2", font=FONT_NAME, font_size=16, color=COLOR_NAVY_DARK, weight=BOLD)
        eq3_orig.next_to(p3, DOWN, buff=0.15)
        sub3 = Text("Substitute values:\n(1) + 2(2) - (3)\n= 1 + 4 - 3 = 2", font=FONT_NAME, font_size=14, color=COLOR_SLATE)
        sub3.next_to(eq3_orig, DOWN, buff=0.15)
        v3 = create_pill("2 = 2  (IDENTITY)", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        v3.next_to(sub3, DOWN, buff=0.2)
        g3 = VGroup(c3, p3, eq3_orig, sub3, v3).move_to(RIGHT*4.2 + UP*y_c)
        
        self.play(
            LaggedStart(
                FadeIn(g1, shift=UP*0.3),
                FadeIn(g2, shift=UP*0.3),
                FadeIn(g3, shift=UP*0.3),
                lag_ratio=0.3
            ),
            run_time=2.0
        )
        self.wait(16.0) # ~34.0s
        
        # 34s - 49.06s: Geometric Unity Conclusion Card
        geo_card = create_glass_card(12.5, 3.6)
        geo_pill = create_pill("GEOMETRIC UNITY IN R³", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=12)
        geo_pill.next_to(geo_card.get_top(), DOWN, buff=0.22)
        
        t_geo1 = Text("Point P(1, 2, 3) is the Unique Common Intersection of all 3 Planes", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        t_geo1.next_to(geo_pill, DOWN, buff=0.25)
        
        t_geo2 = Text("• Algebraic row operations preserve the common intersection manifold.", font=FONT_NAME, font_size=14, color=COLOR_SLATE)
        t_geo3 = Text("• System matrix is non-singular: det(A) = -7 != 0 (guaranteeing a unique solution).", font=FONT_NAME, font_size=14, color=COLOR_ROYAL_BLUE, weight=BOLD)
        t_geo4 = Text("• The algebraic echelon reduction and Euclidean geometry agree with 100% precision.", font=FONT_NAME, font_size=14, color=COLOR_EMERALD, weight=BOLD)
        
        geo_pts = VGroup(t_geo2, t_geo3, t_geo4).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        geo_pts.next_to(t_geo1, DOWN, buff=0.25)
        
        geo_group = VGroup(geo_card, geo_pill, t_geo1, geo_pts).move_to(DOWN*0.5)
        
        self.play(
            FadeOut(top_group), FadeOut(g1), FadeOut(g2), FadeOut(g3),
            FadeIn(geo_group, scale=1.03),
            run_time=2.0
        )
        self.wait(13.0) # Total reaches ~49.06s
```

---

## Section 7: Scene 6 — Summary, Core Takeaways & Credits
**File Path:** `Gaussian_Elimination_Animation/scenes/Scene6_Summary.py` | **Lines:** 104 | **Language:** Python

```python
from manim import *
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.glass_theme import (
    get_glass_background, create_glass_card, create_pill, create_header,
    COLOR_NAVY_DARK, COLOR_SLATE, COLOR_MUTED, COLOR_ROYAL_BLUE,
    COLOR_VIOLET, COLOR_EMERALD, COLOR_PINK, FONT_NAME
)

class Scene6Summary(Scene):
    def construct(self):
        # 1. Background
        bg = get_glass_background()
        self.add(bg)
        
        # 2. Header
        header = create_header("Summary, Academic References & Credits", "SCENE 06 / 06 • KEY TAKEAWAYS & CURRICULUM DISCLOSURE")
        self.play(FadeIn(header, shift=DOWN*0.3), run_time=1.0)
        
        # Target duration: ~44.26s
        # 0s - 18s: 3 Key Takeaways in Glass Cards
        card_w, card_h = 3.8, 4.4
        y_pos = -0.3
        
        # Card 1: Systematic Reduction
        c1 = create_glass_card(card_w, card_h)
        p1 = create_pill("TAKEAWAY 1", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=11)
        p1.next_to(c1.get_top(), DOWN, buff=0.25)
        t1 = Text("Algorithmic\nTriangular Form", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        t1.next_to(p1, DOWN, buff=0.2)
        d1 = Text("Transforms complex coupled\nlinear systems into upper\ntriangular echelon matrices,\neliminating variables\nsystematically without\nguesswork.", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        d1.next_to(t1, DOWN, buff=0.2)
        g1 = VGroup(c1, p1, t1, d1).move_to(LEFT*4.2 + UP*y_pos)
        
        # Card 2: Invariance of Solution Space
        c2 = create_glass_card(card_w, card_h)
        p2 = create_pill("TAKEAWAY 2", bg_color="#F5F3FF", border_color="#DDD6FE", text_color=COLOR_VIOLET, font_size=11)
        p2.next_to(c2.get_top(), DOWN, buff=0.25)
        t2 = Text("Solution\nInvariance", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        t2.next_to(p2, DOWN, buff=0.2)
        d2 = Text("Elementary row operations\n(swapping, scaling, addition)\nare strictly reversible and\npreserve the original system's\nsolution manifold with\n100% fidelity.", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        d2.next_to(t2, DOWN, buff=0.2)
        g2 = VGroup(c2, p2, t2, d2).move_to(UP*y_pos)
        
        # Card 3: Back-Substitution
        c3 = create_glass_card(card_w, card_h)
        p3 = create_pill("TAKEAWAY 3", bg_color="#ECFDF5", border_color="#A7F3D0", text_color=COLOR_EMERALD, font_size=11)
        p3.next_to(c3.get_top(), DOWN, buff=0.25)
        t3 = Text("Clean\nBack-Substitution", font=FONT_NAME, font_size=18, color=COLOR_NAVY_DARK, weight=BOLD)
        t3.next_to(p3, DOWN, buff=0.2)
        d3 = Text("Once echelon form is\nachieved, back-substitution\nunwinds the equations\ncleanly from bottom to top,\ndelivering the exact values\nof each unknown.", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        d3.next_to(t3, DOWN, buff=0.2)
        g3 = VGroup(c3, p3, t3, d3).move_to(RIGHT*4.2 + UP*y_pos)
        
        self.play(
            LaggedStart(
                FadeIn(g1, shift=UP*0.3),
                FadeIn(g2, shift=UP*0.3),
                FadeIn(g3, shift=UP*0.3),
                lag_ratio=0.25
            ),
            run_time=2.0
        )
        self.wait(15.0) # ~18.0s
        
        # 18s - 44.26s: Academic References & Credits Card
        self.play(
            FadeOut(g1), FadeOut(g2), FadeOut(g3),
            run_time=1.2
        )
        
        cred_card = create_glass_card(12.5, 4.6)
        cred_pill = create_pill("ACADEMIC CITATIONS & PRODUCTION DISCLOSURES", bg_color="#EFF6FF", border_color="#BFDBFE", text_color=COLOR_ROYAL_BLUE, font_size=12)
        cred_pill.next_to(cred_card.get_top(), DOWN, buff=0.25)
        
        # Left side: Academic References
        ref_title = Text("Academic References (Curriculum Bibliography):", font=FONT_NAME, font_size=16, color=COLOR_NAVY_DARK, weight=BOLD)
        r1 = Text("1. Strang, Gilbert. 'Introduction to Linear Algebra', 5th Edition, Wellesley-Cambridge Press.", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        r2 = Text("2. Lay, David C., et al. 'Linear Algebra and Its Applications', 6th Edition, Pearson.", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        r3 = Text("3. Axler, Sheldon. 'Linear Algebra Done Right', 4th Edition, Springer UTM.", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        r4 = Text("4. Anton, Howard & Rorres, Chris. 'Elementary Linear Algebra', 11th Edition, Wiley.", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        ref_group = VGroup(ref_title, r1, r2, r3, r4).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        ref_group.next_to(cred_pill, DOWN, buff=0.3).to_edge(LEFT, buff=1.0)
        
        # Divider line
        div = Line(UP*1.2, DOWN*1.2, stroke_color="#CBD5E1", stroke_width=1.5).move_to(RIGHT*0.3 + DOWN*0.4)
        
        # Right side: Production Details & AI Disclosure
        prod_title = Text("Production & Methodology:", font=FONT_NAME, font_size=16, color=COLOR_NAVY_DARK, weight=BOLD)
        p_info1 = Text("• Course: College M3 Linear Algebra Assessment", font=FONT_NAME, font_size=13, color=COLOR_ROYAL_BLUE, weight=BOLD)
        p_info2 = Text("• Animation Engine: Manim Community Edition v0.22.1", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        p_info3 = Text("• Scripting & Math Verification: Python 3.13 & NumPy", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        p_info4 = Text("• Narration: Neural TTS (en-IN-NeerjaNeural)", font=FONT_NAME, font_size=13, color=COLOR_SLATE)
        p_info5 = Text("• Design Language: Modern Glassmorphic Tech UI", font=FONT_NAME, font_size=13, color=COLOR_EMERALD, weight=BOLD)
        prod_group = VGroup(prod_title, p_info1, p_info2, p_info3, p_info4, p_info5).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        prod_group.next_to(div, RIGHT, buff=0.5)
        
        full_cred = VGroup(cred_card, cred_pill, ref_group, div, prod_group).move_to(DOWN*0.3)
        
        self.play(FadeIn(full_cred, scale=0.98), run_time=2.0)
        self.wait(23.0) # Total reaches ~44.26s
```

---

## Section 8: Automation Pipeline & Execution Driver
**File Path:** `Gaussian_Elimination_Animation/main.py` | **Lines:** 105 | **Language:** Python

```python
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
```

---

## Section 9: Academic References & Text Citations
**File Path:** `Gaussian_Elimination_Animation/references.md` | **Lines:** 24 | **Language:** Markdown

```markdown
# Academic References and Citations

## Linear Algebra Core Texts
1. **Strang, Gilbert.** *Introduction to Linear Algebra.* 5th ed., Wellesley-Cambridge Press, 2016.
   - Chapter 2: Solving Linear Equations, Gaussian Elimination, Elementary Matrices.
2. **Lay, David C., Steven R. Lay, and Judi J. McDonald.** *Linear Algebra and Its Applications.* 6th ed., Pearson, 2021.
   - Section 1.1: Systems of Linear Equations.
   - Section 1.2: Row Reduction and Echelon Forms.
3. **Axler, Sheldon.** *Linear Algebra Done Right.* 3rd ed., Springer, 2015.
   - Vector spaces, linear maps, and fundamental row operations.
4. **Golub, Gene H., and Charles F. Van Loan.** *Matrix Computations.* 4th ed., Johns Hopkins University Press, 2013.
   - Chapter 3: General Linear Systems and Numerical Gaussian Elimination.

## Software and Visualization Frameworks
5. **The Manim Community Developers.** *Manim – Mathematical Animation Engine.* Community Edition v0.22.1, 2024. Available at: https://www.manim.community/
6. **3Blue1Brown (Grant Sanderson).** *Essence of Linear Algebra.* YouTube Series, 2016.
7. **FFmpeg Team.** *FFmpeg Multimedia Framework.* 2024. Available at: https://ffmpeg.org/

## Course & Assessment Context
- **Course**: M3 Linear Algebra (Undergraduate Engineering / Mathematics)
- **Topic**: Systematic Row Reduction & Geometric Interpretation of $3 \times 3$ Linear Systems
- **System Solved**:
  $$\begin{cases} x + y + z = 6 \\ 2x - y + z = 3 \\ x + 2y - z = 2 \end{cases} \implies (x^*, y^*, z^*) = (1, 2, 3)$$
```

---

## Section 10: Environment Dependencies & Specification
**File Path:** `Gaussian_Elimination_Animation/requirements.txt` | **Lines:** 6 | **Language:** Text

```text
manim>=0.18.0
numpy>=1.24.0
Pillow>=10.0.0
ffmpeg-python>=0.2.0
scipy>=1.10.0
```

---

