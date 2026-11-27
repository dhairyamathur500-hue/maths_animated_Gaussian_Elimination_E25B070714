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
