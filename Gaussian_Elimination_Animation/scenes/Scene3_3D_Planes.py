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
