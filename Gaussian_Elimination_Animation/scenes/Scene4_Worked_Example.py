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
