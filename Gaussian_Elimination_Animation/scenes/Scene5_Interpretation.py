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
