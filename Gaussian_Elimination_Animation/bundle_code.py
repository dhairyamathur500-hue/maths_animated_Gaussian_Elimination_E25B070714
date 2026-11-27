import os

base = '/Users/dhairyamathur/Desktop/animate 2/Gaussian_Elimination_Animation'
files_to_bundle = [
    ('scenes/glass_theme.py', 'python', 'Section 1: Shared Theme & Custom Mobjects Engine'),
    ('scenes/Scene1_Hook.py', 'python', 'Section 2: Scene 1 — Hook & Coupled Systems Problem Statement'),
    ('scenes/Scene2_Intro.py', 'python', 'Section 3: Scene 2 — Augmented Matrices & Row Operations'),
    ('scenes/Scene3_3D_Planes.py', 'python', 'Section 4: Scene 3 — 3D Geometric Intuition in R³'),
    ('scenes/Scene4_Worked_Example.py', 'python', 'Section 5: Scene 4 — Step-by-Step Worked Example & Elimination'),
    ('scenes/Scene5_Interpretation.py', 'python', 'Section 6: Scene 5 — Verification & Algebraic Interpretation'),
    ('scenes/Scene6_Summary.py', 'python', 'Section 7: Scene 6 — Summary, Core Takeaways & Credits'),
    ('main.py', 'python', 'Section 8: Automation Pipeline & Execution Driver'),
    ('references.md', 'markdown', 'Section 9: Academic References & Text Citations'),
    ('requirements.txt', 'text', 'Section 10: Environment Dependencies & Specification')
]

out_md = os.path.join(base, 'Source_Code_Listing.md')
with open(out_md, 'w', encoding='utf-8') as out_f:
    out_f.write('# M3 Linear Algebra Internal Assessment: Gaussian Elimination Animation\n')
    out_f.write('## Complete Project Source Code Listing & Technical Documentation\n\n')
    out_f.write('**Course:** M3 Linear Algebra  \n')
    out_f.write('**Framework:** Python 3 Community Edition (Manim CE v0.22.1) + FFmpeg  \n')
    out_f.write('**Resolution:** 1920×1080 Full HD (16:9) @ 60 FPS  \n')
    out_f.write('**Target Page Count:** ~8 to 10 Printed Pages (~1,100 Lines of Code)  \n\n')
    out_f.write('---\n\n')
    out_f.write('### Table of Contents\n')
    for i, (rel, lang, title) in enumerate(files_to_bundle, 1):
        anchor = title.lower().replace(' ', '-').replace(':', '').replace('—', '').replace('³', '')
        out_f.write(f'{i}. {title} (`{rel}`)\n')
    out_f.write('\n---\n\n')
    
    total_lines = 0
    for rel, lang, title in files_to_bundle:
        full_p = os.path.join(base, rel)
        if not os.path.exists(full_p):
            continue
        with open(full_p, 'r', encoding='utf-8') as f:
            content = f.read()
        lines = content.count('\n') + 1
        total_lines += lines
        out_f.write(f'## {title}\n')
        out_f.write(f'**File Path:** `Gaussian_Elimination_Animation/{rel}` | **Lines:** {lines} | **Language:** {lang.capitalize()}\n\n')
        out_f.write(f'```{lang}\n')
        out_f.write(content.strip())
        out_f.write('\n```\n\n---\n\n')

print(f'Successfully generated {out_md} with {total_lines} total lines of code.')
