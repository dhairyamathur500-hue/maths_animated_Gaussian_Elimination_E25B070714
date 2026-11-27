import os

subs_data = {
    "scene1": [
        ("00:00:00,500", "00:00:04,500", "Welcome to Linear Algebra."),
        ("00:00:04,800", "00:00:11,500", "Imagine an automated robotics cell balancing three production variables:"),
        ("00:00:11,800", "00:00:16,800", "Component milling time x, robotic assembly y, and inspection z."),
        ("00:00:17,200", "00:00:21,800", "Sensor constraints give us three coupled linear equations:"),
        ("00:00:22,000", "00:00:25,500", "x + y + z = 6 hours,"),
        ("00:00:25,800", "00:00:29,200", "2x - y + z = 3 hours,"),
        ("00:00:29,500", "00:00:33,500", "and x + 2y - z = 2 hours."),
        ("00:00:34,000", "00:00:38,000", "All three equations must be satisfied simultaneously."),
        ("00:00:38,500", "00:00:42,200", "With two variables, substitution is manageable."),
        ("00:00:42,500", "00:00:48,000", "But with multiple coupled variables, basic substitution collapses into a tangle."),
        ("00:00:48,200", "00:00:51,000", "The systematic answer is Gaussian Elimination.")
    ],
    "scene2": [
        ("00:00:00,500", "00:00:06,000", "Named after Carl Friedrich Gauss, Gaussian Elimination is the foundational algorithm."),
        ("00:00:06,300", "00:00:11,500", "It solves coupled systems of linear equations methodically."),
        ("00:00:11,800", "00:00:17,500", "We streamline the system into an augmented matrix [A | b],"),
        ("00:00:17,800", "00:00:23,200", "separating the coefficient matrix A from the constant vector b."),
        ("00:00:23,500", "00:00:28,500", "Our goal is to reach Row Echelon Form: an upper triangular structure,"),
        ("00:00:28,800", "00:00:34,000", "with leading entries called pivots, and zeros everywhere beneath them."),
        ("00:00:34,300", "00:00:38,500", "We achieve this using three reversible Elementary Row Operations:"),
        ("00:00:38,800", "00:00:41,200", "One: Swapping two rows."),
        ("00:00:41,500", "00:00:44,200", "Two: Multiplying a row by a non-zero scalar."),
        ("00:00:44,500", "00:00:48,200", "And Three: Adding a scalar multiple of one row to another.")
    ],
    "scene3": [
        ("00:00:00,500", "00:00:04,500", "Let us visualize the geometry in three dimensions."),
        ("00:00:04,800", "00:00:09,800", "In R³, each linear equation defines a flat two-dimensional plane."),
        ("00:00:10,000", "00:00:14,200", "Two non-parallel equations intersect along a continuous line."),
        ("00:00:14,500", "00:00:19,200", "When we introduce our third plane, it slices across that line,"),
        ("00:00:19,500", "00:00:24,000", "intersecting at exactly one unique point in space."),
        ("00:00:24,200", "00:00:29,000", "This intersection point (x, y, z) is the simultaneous solution."),
        ("00:00:29,300", "00:00:35,500", "Row operations preserve this intersection, rotating planes into triangular form"),
        ("00:00:35,800", "00:00:42,200", "while keeping the intersection point completely invariant.")
    ],
    "scene4": [
        ("00:00:00,500", "00:00:05,000", "Now, let us solve our system step by step using Gaussian elimination."),
        ("00:00:05,300", "00:00:11,500", "Our initial augmented matrix contains rows [1 1 1 | 6], [2 -1 1 | 3], [1 2 -1 | 2]."),
        ("00:00:11,800", "00:00:16,500", "Our first pivot is 1 in Row 1. We eliminate the entries below it."),
        ("00:00:16,800", "00:00:22,000", "Operation 1: Row 2 becomes Row 2 minus 2 times Row 1."),
        ("00:00:22,200", "00:00:26,500", "2 - 2(1) = 0,  -1 - 2(1) = -3,  1 - 2(1) = -1,  3 - 2(6) = -9."),
        ("00:00:26,800", "00:00:32,000", "Row 2 is now: [ 0  -3  -1 | -9 ]."),
        ("00:00:32,300", "00:00:37,500", "Operation 2: Row 3 becomes Row 3 minus Row 1."),
        ("00:00:37,800", "00:00:42,500", "1 - 1 = 0,  2 - 1 = 1,  -1 - 1 = -2,  2 - 6 = -4."),
        ("00:00:42,800", "00:00:48,000", "Row 3 is now: [ 0   1  -2 | -4 ]. Column 1 is cleared!"),
        ("00:00:48,300", "00:00:54,500", "Next, normalize the second pivot: Row 2 becomes -(1/3) times Row 2."),
        ("00:00:54,800", "00:01:00,500", "-3 scales to 1, -1 scales to 1/3, and -9 scales to 3."),
        ("00:01:00,800", "00:01:05,500", "Row 2 is now: [ 0   1  1/3 | 3 ]."),
        ("00:01:05,800", "00:01:11,500", "Next, eliminate entry below Pivot 2: Row 3 becomes Row 3 minus Row 2."),
        ("00:01:11,800", "00:01:17,500", "1 - 1 = 0,  -2 - 1/3 = -7/3,  and -4 - 3 = -7."),
        ("00:01:17,800", "00:01:23,500", "Now scale Row 3: R3 becomes -(3/7) times R3."),
        ("00:01:23,800", "00:01:29,500", "-7/3 times -(3/7) = 1, and -7 times -(3/7) = 3."),
        ("00:01:29,800", "00:01:34,500", "We have achieved Row Echelon Form!"),
        ("00:01:35,000", "00:01:39,000", "Now we perform back-substitution."),
        ("00:01:39,200", "00:01:43,000", "From Row 3: z = 3."),
        ("00:01:43,200", "00:01:48,500", "In Row 2: y + (1/3)(3) = 3  =>  y + 1 = 3  =>  y = 2."),
        ("00:01:48,800", "00:01:54,500", "In Row 1: x + 2 + 3 = 6  =>  x + 5 = 6  =>  x = 1."),
        ("00:01:54,800", "00:02:00,500", "Our complete unique solution is: x = 1, y = 2, z = 3.")
    ],
    "scene5": [
        ("00:00:00,500", "00:00:05,000", "Let us verify and interpret our solution."),
        ("00:00:05,300", "00:00:11,500", "We substitute x = 1, y = 2, and z = 3 back into all three original equations."),
        ("00:00:11,800", "00:00:17,500", "Equation 1: (1) + (2) + (3) = 6. Verified!"),
        ("00:00:17,800", "00:00:24,000", "Equation 2: 2(1) - (2) + (3) = 2 - 2 + 3 = 3. Verified!"),
        ("00:00:24,300", "00:00:30,500", "Equation 3: (1) + 2(2) - (3) = 1 + 4 - 3 = 2. Verified!"),
        ("00:00:30,800", "00:00:37,500", "Geometrically, (1, 2, 3) is the exact spatial intersection of all three planes."),
        ("00:00:37,800", "00:00:48,500", "Algebraic row reduction and spatial Euclidean geometry agree with complete precision.")
    ],
    "scene6": [
        ("00:00:00,500", "00:00:05,000", "To summarize, remember three key takeaways:"),
        ("00:00:05,300", "00:00:11,200", "First: Gaussian elimination systematically simplifies systems into triangular form."),
        ("00:00:11,500", "00:00:17,500", "Second: Elementary row operations are reversible and preserve the solution set."),
        ("00:00:17,800", "00:00:23,500", "Third: Back-substitution cleanly unwinds the system from bottom to top."),
        ("00:00:23,800", "00:00:29,500", "Prepared for College M3 Linear Algebra Internal Assessment."),
        ("00:00:29,800", "00:00:38,500", "References: Strang, Lay, and Axler Linear Algebra curricula."),
        ("00:00:38,800", "00:00:44,000", "Thank you for watching, and keep exploring the beauty of mathematics.")
    ]
}

for scene_id, entries in subs_data.items():
    srt_path = f"Gaussian_Elimination_Animation/subtitles/{scene_id}.srt"
    with open(srt_path, "w") as f:
        for idx, (st, en, txt) in enumerate(entries, 1):
            f.write(f"{idx}\n{st} --> {en}\n{txt}\n\n")

print("Subtitles generated successfully!")
