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
