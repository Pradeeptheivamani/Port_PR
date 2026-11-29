import os
os.environ['MPLCONFIGDIR'] = os.path.abspath('public')
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

prop = FontProperties(family='sans-serif', weight='bold')

letters = ["P", "R", "A", "D", "E", "E", "P"]

# Target viewBox: 0 0 1408 294
target_w = 1408
target_h = 294

# First measure the whole word "PRADEEP" to get accurate relative metrics
tp_full = TextPath((0, 0), "PRADEEP", size=240, prop=prop)
full_verts = tp_full.vertices
xmin_full = min(v[0] for v in full_verts)
xmax_full = max(v[0] for v in full_verts)
ymin_full = min(v[1] for v in full_verts)
ymax_full = max(v[1] for v in full_verts)

full_orig_w = xmax_full - xmin_full
full_orig_h = ymax_full - ymin_full

desired_h = 240
scale = desired_h / full_orig_h
scaled_full_w = full_orig_w * scale

# Total horizontal margin to center the word in 1408
margin_x = (target_w - scaled_full_w) / 2
# Vertical baseline
base_y = (target_h - desired_h) / 2 + (ymax_full * scale)

print(f"scaled_full_w: {scaled_full_w}, margin_x: {margin_x}, base_y: {base_y}")

# Now let's calculate exact per-letter paths while preserving original kerning!
# In matplotlib, TextPath can be created letter by letter or we can track x offsets
letter_paths = []

curr_x = 0
for idx, char in enumerate(letters):
    # Textpath from 0 to current char
    tp_prefix = TextPath((0, 0), "".join(letters[:idx+1]), size=240, prop=prop)
    tp_prev = TextPath((0, 0), "".join(letters[:idx]), size=240, prop=prop) if idx > 0 else None
    
    # Or create TextPath for char at offset curr_x
    tp_char = TextPath((curr_x, 0), char, size=240, prop=prop)
    
    # Find char width
    tp_single = TextPath((0, 0), char, size=240, prop=prop)
    char_w = max(v[0] for v in tp_single.vertices) - min(v[0] for v in tp_single.vertices)
    
    # Better yet, get accurate font advance from prefix length difference!
    if tp_prev:
        advance = tp_prefix.vertices[-1][0] - tp_prev.vertices[-1][0]
    else:
        advance = char_w
        
    vertices = tp_char.vertices
    codes = tp_char.codes
    
    d_parts = []
    i = 0
    while i < len(codes):
        c = codes[i]
        v = vertices[i]
        x = v[0] * scale + margin_x
        y = -v[1] * scale + base_y
        
        if c == 1:
            d_parts.append(f"M{x:.1f} {y:.1f}")
            i += 1
        elif c == 2:
            d_parts.append(f"L{x:.1f} {y:.1f}")
            i += 1
        elif c == 3:
            v_c = vertices[i]
            v_e = vertices[i+1]
            x_c = v_c[0] * scale + margin_x
            y_c = -v_c[1] * scale + base_y
            x_e = v_e[0] * scale + margin_x
            y_e = -v_e[1] * scale + base_y
            d_parts.append(f"Q{x_c:.1f} {y_c:.1f} {x_e:.1f} {y_e:.1f}")
            i += 2
        elif c == 4:
            v_c1 = vertices[i]
            v_c2 = vertices[i+1]
            v_e = vertices[i+2]
            x_c1 = v_c1[0] * scale + margin_x
            y_c1 = -v_c1[1] * scale + base_y
            x_c2 = v_c2[0] * scale + margin_x
            y_c2 = -v_c2[1] * scale + base_y
            x_e = v_e[0] * scale + margin_x
            y_e = -v_e[1] * scale + base_y
            d_parts.append(f"C{x_c1:.1f} {y_c1:.1f} {x_c2:.1f} {y_c2:.1f} {x_e:.1f} {y_e:.1f}")
            i += 3
        elif c == 79:
            d_parts.append("Z")
            i += 1
        else:
            i += 1
            
    letter_paths.append(" ".join(d_parts))
    # advance x
    curr_x += char_w + 35 # slight tracking

print(f"Generated {len(letter_paths)} individual letter paths!")

with open('individual_letters.py', 'w') as f:
    f.write(f"letter_paths = {letter_paths}\n")
