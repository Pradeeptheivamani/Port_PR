import os
os.environ['MPLCONFIGDIR'] = os.path.abspath('public')
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

prop = FontProperties(family='sans-serif', weight='bold')
chars = ["P", "R", "A", "D", "E", "E", "P"]

target_w = 1408
target_h = 294

# Get natural advances
tp_full = TextPath((0, 0), "PRADEEP", size=200, prop=prop)
xmin = min(v[0] for v in tp_full.vertices)
xmax = max(v[0] for v in tp_full.vertices)
ymin = min(v[1] for v in tp_full.vertices)
ymax = max(v[1] for v in tp_full.vertices)

natural_w = xmax - xmin
natural_h = ymax - ymin

desired_w = 1320
scale_factor = desired_w / natural_w

desired_h = natural_h * scale_factor
margin_x = (target_w - desired_w) / 2
base_y = (target_h - desired_h) / 2 + (ymax * scale_factor)

print(f"natural_w: {natural_w}, natural_h: {natural_h}, scale_factor: {scale_factor}")
print(f"desired_w: {desired_w}, desired_h: {desired_h}, margin_x: {margin_x}, base_y: {base_y}")

# Measure prefix widths to get exact letter offsets
svg_paths = []

for idx, char in enumerate(chars):
    # Prefix up to idx
    if idx == 0:
        offset_x = 0
    else:
        tp_prev = TextPath((0, 0), "".join(chars[:idx]), size=200, prop=prop)
        offset_x = max(v[0] for v in tp_prev.vertices)
        
    tp_char = TextPath((offset_x, 0), char, size=200, prop=prop)
    
    vertices = tp_char.vertices
    codes = tp_char.codes
    
    d_parts = []
    i = 0
    while i < len(codes):
        c = codes[i]
        v = vertices[i]
        x = v[0] * scale_factor + margin_x
        y = -v[1] * scale_factor + base_y
        
        if c == 1:
            d_parts.append(f"M{x:.1f} {y:.1f}")
            i += 1
        elif c == 2:
            d_parts.append(f"L{x:.1f} {y:.1f}")
            i += 1
        elif c == 3:
            v_c = vertices[i]
            v_e = vertices[i+1]
            x_c = v_c[0] * scale_factor + margin_x
            y_c = -v_c[1] * scale_factor + base_y
            x_e = v_e[0] * scale_factor + margin_x
            y_e = -v_e[1] * scale_factor + base_y
            d_parts.append(f"Q{x_c:.1f} {y_c:.1f} {x_e:.1f} {y_e:.1f}")
            i += 2
        elif c == 4:
            v_c1 = vertices[i]
            v_c2 = vertices[i+1]
            v_e = vertices[i+2]
            x_c1 = v_c1[0] * scale_factor + margin_x
            y_c1 = -v_c1[1] * scale_factor + base_y
            x_c2 = v_c2[0] * scale_factor + margin_x
            y_c2 = -v_c2[1] * scale_factor + base_y
            x_e = v_e[0] * scale_factor + margin_x
            y_e = -v_e[1] * scale_factor + base_y
            d_parts.append(f"C{x_c1:.1f} {y_c1:.1f} {x_c2:.1f} {y_c2:.1f} {x_e:.1f} {y_e:.1f}")
            i += 3
        elif c == 79:
            d_parts.append("Z")
            i += 1
        else:
            i += 1
            
    svg_paths.append(" ".join(d_parts))

# Add a distinctive signature tilted geometric accent (like noth.in's apostrophe)
# A bold angled parallelogram / dot accent at the end
accent_path = f"M1345 50 L1395 50 L1365 140 L1315 140 Z"

print(f"Total letter paths: {len(svg_paths)}")

svg_group = f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {target_w} {target_h}" fill="none" class="nothin-hero-svg pradeep-hero-svg">\n'
for idx, (p, char) in enumerate(zip(svg_paths, chars)):
    svg_group += f'  <path d="{p}" fill="currentColor" class="hero-letter letter-{idx}" data-char="{char}"></path>\n'
svg_group += f'  <path d="{accent_path}" fill="currentColor" class="hero-letter nothin-apos pradeep-accent" data-char="accent"></path>\n'
svg_group += '</svg>'

with open('pradeep_multiletter_svg.html', 'w', encoding='utf-8') as f:
    f.write(svg_group)

print("Saved pradeep_multiletter_svg.html successfully!")
