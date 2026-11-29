import os
import matplotlib
os.environ['MPLCONFIGDIR'] = os.path.abspath('public')
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
import matplotlib.font_manager as fm

# Check if we can use PPNeueMontreal or Arial Black / Helvetica / Montserrat Bold
font_path = 'public/assets/fonts/PPNeueMontreal-Bold.woff2'

# Let's see if we can convert woff2 to ttf using fontTools
from fontTools.ttLib import TTFont
font = TTFont(font_path)
ttf_path = 'public/assets/fonts/PPNeueMontreal-Bold.ttf'
font.save(ttf_path)
print(f"Saved TTF to {ttf_path}")

prop = FontProperties(fname=ttf_path, weight='bold')

# Create path for PRADEEP
# Target height ~280, baseline ~230
tp = TextPath((0, 0), "PRADEEP", size=240, prop=prop)
vertices = tp.vertices
codes = tp.codes

# Find bounding box
xmin = min(v[0] for v in vertices)
xmax = max(v[0] for v in vertices)
ymin = min(v[1] for v in vertices)
ymax = max(v[1] for v in vertices)

width = xmax - xmin
height = ymax - ymin
print(f"PRADEEP bbox: width={width}, height={height}, xmin={xmin}, ymin={ymin}")

# Target viewBox: 0 0 1408 294
target_h = 240
target_w = 1408

# Scale to fit nicely with breathing room
scale_y = target_h / height
scale_x = scale_y # keep aspect ratio

# In SVG, y is inverted compared to font coordinates (y goes down in SVG)
# Let's generate clean SVG path string
def to_svg_path(tp, target_height=294, max_width=1408):
    paths = []
    # We can use matplotlib's path to SVG conversion or build d string
    # Let's build d string
    vertices = tp.vertices
    codes = tp.codes
    
    xmin = min(v[0] for v in vertices)
    xmax = max(v[0] for v in vertices)
    ymin = min(v[1] for v in vertices)
    ymax = max(v[1] for v in vertices)
    
    orig_w = xmax - xmin
    orig_h = ymax - ymin
    
    # Scale so height fits around 260px in 294px canvas
    desired_h = 240
    scale = desired_h / orig_h
    
    scaled_w = orig_w * scale
    
    # Center horizontally in max_width
    dx = (max_width - scaled_w) / 2 - (xmin * scale)
    # y coordinates: invert and position
    # in font, ymax is top (~180), ymin is bottom (~ -40)
    dy = (target_height - desired_h) / 2 + (ymax * scale)
    
    d_parts = []
    i = 0
    while i < len(codes):
        c = codes[i]
        v = vertices[i]
        x = v[0] * scale + dx
        y = -v[1] * scale + dy
        
        if c == 1: # MOVETO
            d_parts.append(f"M{x:.2f} {y:.2f}")
            i += 1
        elif c == 2: # LINETO
            d_parts.append(f"L{x:.2f} {y:.2f}")
            i += 1
        elif c == 3: # CURVE3 (quadratic)
            # Quadratic bezier: control, end
            v_ctrl = vertices[i]
            v_end = vertices[i+1]
            x_c = v_ctrl[0] * scale + dx
            y_c = -v_ctrl[1] * scale + dy
            x_e = v_end[0] * scale + dx
            y_e = -v_end[1] * scale + dy
            d_parts.append(f"Q{x_c:.2f} {y_c:.2f} {x_e:.2f} {y_e:.2f}")
            i += 2
        elif c == 4: # CURVE4 (cubic)
            v_c1 = vertices[i]
            v_c2 = vertices[i+1]
            v_end = vertices[i+2]
            x_c1 = v_c1[0] * scale + dx
            y_c1 = -v_c1[1] * scale + dy
            x_c2 = v_c2[0] * scale + dx
            y_c2 = -v_c2[1] * scale + dy
            x_e = v_end[0] * scale + dx
            y_e = -v_end[1] * scale + dy
            d_parts.append(f"C{x_c1:.2f} {y_c1:.2f} {x_c2:.2f} {y_c2:.2f} {x_e:.2f} {y_e:.2f}")
            i += 3
        elif c == 79: # CLOSEPOLY
            d_parts.append("Z")
            i += 1
        else:
            i += 1
            
    return " ".join(d_parts)

path_pradeep = to_svg_path(tp, 294, 1408)

# Single letter P for loader
tp_p = TextPath((0, 0), "P", size=100, prop=prop)
path_p = to_svg_path(tp_p, 120, 99)

print("Generated path_pradeep length:", len(path_pradeep))
print("Generated path_p length:", len(path_p))

with open('pradeep_svg_path.txt', 'w', encoding='utf-8') as f:
    f.write(path_pradeep)

with open('p_loader_path.txt', 'w', encoding='utf-8') as f:
    f.write(path_p)

print("Saved SVG path data!")
