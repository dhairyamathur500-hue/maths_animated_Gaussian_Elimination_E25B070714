import asyncio
import edge_tts
import json
import subprocess

# Tightly scripted, high-impact college lecturer narration matching 5-minute target (<7 min hard limit)
scripts = {
    "scene1": """Welcome to Linear Algebra. Imagine an automated robotics cell balancing three production variables: component milling time x, robotic assembly y, and inspection z.
Sensor constraints give us three coupled linear equations:
x plus y plus z equals 6,
2x minus y plus z equals 3,
and x plus 2y minus z equals 2.
All three equations must be satisfied simultaneously.
With two variables, substitution is manageable. But with three, four, or dozens of coupled variables, basic substitution collapses into an unmanageable tangle.
How do engineers solve such systems systematically?
The answer is Gaussian Elimination.""",

    "scene2": """Named after Carl Friedrich Gauss, Gaussian Elimination is the foundational algorithm for solving systems of linear equations.
We streamline the system by converting it into an augmented matrix, separating the coefficient matrix A from the constant vector b.
Our goal is to reach Row Echelon Form: an upper triangular structure with leading entries called pivots, and zeros everywhere below them.
We achieve this using three reversible Elementary Row Operations:
One: Swapping two rows.
Two: Multiplying a row by a non-zero scalar.
And Three: Adding a scalar multiple of one row to another.
These operations preserve the exact solution set while exposing the solution with crystal clarity.""",

    "scene3": """Let us visualize the geometry in three dimensions.
In R3, each linear equation defines a flat two-dimensional plane.
A single equation gives an infinite plane.
Two non-parallel equations intersect along a continuous line of shared solutions.
When we introduce our third plane, it slices across that line at exactly one unique point in space.
This intersection point, with coordinates x, y, and z, is the simultaneous solution to all three equations.
Row operations preserve this intersection, rotating the planes into an upper triangular system while keeping the intersection point completely unchanged.""",

    "scene4": """Now, let us solve our system step by step using Gaussian elimination.
Our augmented matrix has rows:
Row 1: 1, 1, 1, augmented with 6.
Row 2: 2, negative 1, 1, augmented with 3.
Row 3: 1, 2, negative 1, augmented with 2.
Our first pivot is 1 in Row 1. We eliminate the entries below it.
Operation 1: Row 2 becomes Row 2 minus 2 times Row 1.
Calculating each entry:
2 minus 2 times 1 is 0.
Negative 1 minus 2 times 1 is negative 3.
1 minus 2 times 1 is negative 1.
And 3 minus 2 times 6 is negative 9.
Row 2 is now: 0, negative 3, negative 1, bar negative 9.
Operation 2: Row 3 becomes Row 3 minus Row 1.
1 minus 1 is 0.
2 minus 1 is 1.
Negative 1 minus 1 is negative 2.
And 2 minus 6 is negative 4.
Row 3 is now: 0, 1, negative 2, bar negative 4.
Next, we normalize the second pivot: Row 2 becomes negative one-third times Row 2.
This scales negative 3 to 1, negative 1 to one-third, and negative 9 to 3.
Row 2 is now: 0, 1, one-third, bar 3.
Next, eliminate entry two in Row 3: Row 3 becomes Row 3 minus Row 2.
1 minus 1 is 0.
Negative 2 minus one-third is negative 7 over 3.
And negative 4 minus 3 is negative 7.
Row 3 is: 0, 0, negative 7 over 3, bar negative 7.
To make the third pivot 1, we multiply Row 3 by negative 3 over 7:
Row 3 becomes negative 3 over 7 times Row 3.
This yields 0, 0, 1, bar 3.
We have achieved Row Echelon Form!
Now we perform back-substitution:
From Row 3, we immediately obtain z equals 3.
In Row 2: y plus one-third of 3 equals 3, giving y plus 1 equals 3, so y equals 2.
In Row 1: x plus 2 plus 3 equals 6, giving x plus 5 equals 6, so x equals 1.
Our solution is x equals 1, y equals 2, and z equals 3.""",

    "scene5": """Let us verify and interpret our solution.
We substitute x equals 1, y equals 2, and z equals 3 back into all three original equations.
In Equation 1: 1 plus 2 plus 3 equals 6. Verified!
In Equation 2: 2 times 1 minus 2 plus 3 equals 3. Verified!
In Equation 3: 1 plus 2 times 2 minus 3 equals 2. Verified!
All three equations are satisfied simultaneously.
Geometrically, the point (1, 2, 3) is the exact spatial intersection where all three planes meet in three-dimensional space.
The algebra and the geometry agree with complete mathematical precision.""",

    "scene6": """To summarize, remember three key takeaways:
First: Gaussian elimination systematically transforms coupled linear systems into triangular form.
Second: Elementary row operations are reversible and strictly preserve the solution set.
Third: Back-substitution cleanly unwinds the system from bottom to top.
This presentation was prepared for the College M3 Linear Algebra Internal Assessment.
Key references include Gilbert Strang's Introduction to Linear Algebra, David C. Lay's Linear Algebra and Its Applications, and Sheldon Axler's Linear Algebra Done Right.
Thank you for watching, and keep exploring the beauty of mathematics."""
}

VOICE = "en-IN-NeerjaNeural"

async def generate_all():
    durations = {}
    for scene_id, text in scripts.items():
        mp3_path = f"Gaussian_Elimination_Animation/narration/{scene_id}.mp3"
        print(f"Generating voice for {scene_id} using {VOICE}...")
        communicate = edge_tts.Communicate(text, VOICE, rate="+6%", pitch="+0Hz")
        await communicate.save(mp3_path)
        
        # Get duration using ffprobe
        cmd = [
            "ffprobe", "-v", "error", "-show_entries",
            "format=duration", "-of", "default=noprint_wrappers=1:nokey=1",
            mp3_path
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, text=True)
        dur = float(res.stdout.strip())
        durations[scene_id] = dur
        print(f"  -> {scene_id} duration: {dur:.2f} seconds")
        
        with open(f"Gaussian_Elimination_Animation/narration/{scene_id}.txt", "w") as f:
            f.write(text)
            
    total_dur = sum(durations.values())
    print(f"\nTotal narration duration: {total_dur:.2f} seconds ({total_dur/60:.2f} minutes)")
    
    with open("Gaussian_Elimination_Animation/narration/durations.json", "w") as f:
        json.dump(durations, f, indent=2)

if __name__ == "__main__":
    asyncio.run(generate_all())
