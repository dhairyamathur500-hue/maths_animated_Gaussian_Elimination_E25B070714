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
