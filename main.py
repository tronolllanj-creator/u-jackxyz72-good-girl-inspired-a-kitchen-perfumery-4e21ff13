# Build and write the Good Girl inspired entry
TEXT = "Good Girl Inspired: A Kitchen Perfumery Blend\nOriginal DIY recipe inspired by Carolina Herrera Good Girl public notes only: almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla. Not the proprietary formula.\n\nHeart: 0.6 g tuberose absolute\n0.5 g jasmine sambac absolute\nMiddle: 0.5 g black coffee absolute\n0.5 g cacao absolute\nBase: 0.4 g almond accord\n0.3 g tonka bean absolute\n0.8 g vanilla absolute\n26.4 g perfumer's alcohol\nTotal 30.0 g\n\n1. Tare glass bottle on 0.1 g scale. Weigh base, middle, then heart into bottle.\n2. Add alcohol. Cap and shake gently. Keep from flame.\n3. Macerate in cool dark place 3-4 weeks. Shake daily first week, then weekly. Rest 2 days. Filter if cloudy.\n4. Patch test inside elbow, wait 24 hours. Do not use if red or itchy. Avoid eyes and broken skin. Keep from children."

import os
import sys

# Determine output directory (default /output)
raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
out_dir = raw_dir if raw_dir else "/output"

# Build content with single trailing newline
content = TEXT + "\n"

# Validate length and non-empty content; 1 <= len(content) <= 1000 and content.strip() holds
if not (1 <= len(content) <= 1000 and content.strip()):
    raise ValueError("content failed validation: must be 1-1000 chars and non-blank")

# Ensure output directory exists
try:
    os.makedirs(out_dir, exist_ok=True)
except Exception:
    pass

# Primary output path
primary_path = os.sep.join((out_dir, "entry.txt"))

with open(primary_path, "w", encoding="utf-8") as fh:
    fh.write(content)

# Best-effort secondary write when dir is not /output
if os.path.abspath(out_dir) != os.path.abspath("/output"):
    secondary_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(secondary_path, "w", encoding="utf-8") as fh2:
            fh2.write(content)
    except Exception:
        pass

# Print output path and character count (deterministic)
print(primary_path)
print(len(content))