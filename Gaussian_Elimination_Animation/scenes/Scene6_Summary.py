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
