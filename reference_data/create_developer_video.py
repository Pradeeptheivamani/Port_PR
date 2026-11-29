import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
import math

os.makedirs('public/assets/videos', exist_ok=True)
video_path = 'public/assets/videos/developer_showreel.mp4'

width, height = 1280, 720
fps = 30
duration = 14 # seconds
total_frames = fps * duration

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(video_path, fourcc, fps, (width, height))

try:
    font_mono_lg = ImageFont.truetype("arial.ttf", 36)
    font_mono_md = ImageFont.truetype("arial.ttf", 24)
    font_mono_sm = ImageFont.truetype("arial.ttf", 18)
    font_mono_title = ImageFont.truetype("arialbd.ttf", 54)
    font_mono_sub = ImageFont.truetype("arialbd.ttf", 28)
except:
    font_mono_lg = ImageFont.load_default()
    font_mono_md = ImageFont.load_default()
    font_mono_sm = ImageFont.load_default()
    font_mono_title = ImageFont.load_default()
    font_mono_sub = ImageFont.load_default()

print(f"Generating developer video ({total_frames} frames)...")

scenes = [
    {
        "title": "PRADEEP T // ARCHITECTURE REEL",
        "subtitle": "STUDENT SOFTWARE DEVELOPER — PAPANASAM, TAMIL NADU",
        "badge": "INITIALIZING SYSTEM RUNTIME",
        "lines": [
            "$ Initializing full-stack runtime environment...",
            "$ Loading core: React, Node.js, Microservices, Python, Qdrant",
            "$ Target: Scalable systems, high-throughput architectures, practical products",
            "$ Location: Muthayammal Engineering College (2024 - 2028)"
        ],
        "accent": (0, 255, 136)
    },
    {
        "title": "FEATURED PROJECT: SUBSAVER",
        "subtitle": "STOP SURPRISE SUBSCRIPTION CHARGES",
        "badge": "100% PRIVATE & CLIENT-SIDE ONLY",
        "lines": [
            "• Private UPI AutoPay & Recurring Expense Intelligence for India",
            "• Zero bank scraping / Zero credentials / Offline-first LocalStorage",
            "• Dynamic spending forecast calendar, plan optimizer, and CSV/RFC 5545 export",
            "• Live Demo: subsaver-omega.vercel.app/app | GitHub: Pradeeptheivamani/Subsaver"
        ],
        "accent": (56, 189, 248)
    },
    {
        "title": "AI & COMPUTER VISION PLATFORMS",
        "subtitle": "INTELLIGENT CITIZEN & AGRICULTURAL ENGINES",
        "badge": "MACHINE LEARNING + VECTOR SEARCH",
        "lines": [
            "• Smart India Scheme Recommendation Engine (Qdrant Vector DB, FastAPI, NLP)",
            "• AgriNova: Deep Learning CNN Crop Disease Detection from Leaf Imagery",
            "• Automated severity ranking, remedy guidelines, and multilingual support",
            "• Bridging research models into high-reliability production web applications"
        ],
        "accent": (168, 85, 247)
    },
    {
        "title": "MICROSERVICES & SYSTEM DESIGN",
        "subtitle": "AI GRIEVANCE MANAGEMENT PLATFORM",
        "badge": "EVENT-DRIVEN ARCHITECTURE",
        "lines": [
            "• Automated public grievance triage & NLP topic categorization",
            "• Decoupled microservices architecture with resilient API Gateway",
            "• Dynamic priority escalation, department routing & MongoDB audit trails",
            "• High-concurrency ticket dispatch and real-time resolution metrics"
        ],
        "accent": (234, 179, 8)
    },
    {
        "title": "ALGORITHMIC PROBLEM SOLVING",
        "subtitle": "400+ LEETCODE PROBLEMS SOLVED",
        "badge": "DATA STRUCTURES & COMPETITIVE PROGRAMMING",
        "lines": [
            "• Solved 400+ LeetCode problems (Profile: leetcode.com/u/Pradeep182838)",
            "• Mastery across: Binary Search, Dynamic Programming, Graphs, Trees, System Design",
            "• 1st Prize — Prompt Engineering Competition (V.S.B Engineering College, Karur)",
            "• Top 10 Finalist — HackeIndia National Level Hackathon"
        ],
        "accent": (249, 115, 22)
    },
    {
        "title": "TECHNICAL CAPABILITIES MATRIX",
        "subtitle": "READY TO CONTRIBUTE & SCALE IMPACT",
        "badge": "PRADEEP T — AVAILABLE FOR SUMMER 2025/2026",
        "lines": [
            "• Languages: C, Python, Java, JavaScript",
            "• Frontend: React, Next.js, Tailwind CSS, HTML5",
            "• Backend & Storage: Node.js, REST APIs, Microservices, MongoDB, PostgreSQL, Redis",
            "• Contact: github.com/Pradeeptheivamani • linkedin.com/in/pradeep-t-7aa684338"
        ],
        "accent": (0, 255, 136)
    }
]

scene_duration = total_frames / len(scenes)

for frame_idx in range(total_frames):
    scene_idx = min(int(frame_idx / scene_duration), len(scenes) - 1)
    scene = scenes[scene_idx]
    scene_progress = (frame_idx % scene_duration) / scene_duration
    
    # Create PIL image
    img = Image.new('RGB', (width, height), color=(8, 8, 10))
    draw = ImageDraw.Draw(img)
    
    # Background subtle grid pattern
    grid_spacing = 40
    for x in range(0, width, grid_spacing):
        draw.line([(x, 0), (x, height)], fill=(20, 20, 25), width=1)
    for y in range(0, height, grid_spacing):
        draw.line([(0, y), (width, y)], fill=(20, 20, 25), width=1)
        
    # Top HUD Bar
    draw.rectangle([(40, 30), (width - 40, 75)], fill=(16, 16, 20), outline=(40, 40, 50))
    draw.text((60, 42), "PRADEEP T // DEV_OS v2.6", fill=(255, 255, 255), font=font_mono_sm)
    
    # Recording blinker
    if (frame_idx // 15) % 2 == 0:
        draw.ellipse([(width - 250, 47), (width - 238, 59)], fill=(234, 56, 76))
    draw.text((width - 225, 42), "REC // 1080P 30FPS", fill=(200, 200, 200), font=font_mono_sm)
    draw.text((width - 90, 42), f"{frame_idx/fps:.1f}s", fill=(120, 120, 120), font=font_mono_sm)
    
    # Badge
    accent_rgb = scene["accent"]
    badge_text = f"[ {scene['badge']} ]"
    draw.text((60, 110), badge_text, fill=accent_rgb, font=font_mono_sm)
    
    # Big Title with slight slide-in
    slide_offset = int((1.0 - min(1.0, scene_progress * 4)) * 30)
    draw.text((60, 145 + slide_offset), scene["title"], fill=(255, 255, 255), font=font_mono_title)
    draw.text((60, 215 + slide_offset), scene["subtitle"], fill=(160, 160, 170), font=font_mono_sub)
    
    # Card Container for Details
    draw.rectangle([(50, 270), (width - 50, 630)], fill=(14, 14, 18), outline=(35, 35, 45))
    
    # Header inside card
    draw.rectangle([(50, 270), (width - 50, 315)], fill=(22, 22, 28))
    draw.text((70, 282), "TERMINAL INSPECTOR // ARCHITECTURE LOGS", fill=(150, 150, 160), font=font_mono_sm)
    
    # Draw scene lines with typewriter pacing
    line_y = 345
    for i, line in enumerate(scene["lines"]):
        line_reveal = min(1.0, max(0.0, (scene_progress * 3.5) - (i * 0.2)))
        char_count = int(len(line) * line_reveal)
        displayed_line = line[:char_count]
        
        # Color bullet / dollar specially
        draw.text((80, line_y), displayed_line, fill=(230, 230, 240), font=font_mono_md)
        line_y += 55
        
    # Animated Sine Wave Graphic on the bottom right of the card
    wave_x_start = width - 380
    wave_y_center = 560
    for w_i in range(300):
        w_x = wave_x_start + w_i
        w_val = math.sin((w_i * 0.05) + (frame_idx * 0.2)) * 25 * (math.sin(w_i * 0.01) + 1.2)
        draw.point((w_x, int(wave_y_center + w_val)), fill=accent_rgb)
    
    # Bottom Timeline Progress Bar
    progress_w = int((width - 80) * (frame_idx / total_frames))
    draw.rectangle([(40, height - 45), (width - 40, height - 37)], fill=(30, 30, 35))
    draw.rectangle([(40, height - 45), (40 + progress_w, height - 37)], fill=accent_rgb)
    
    # Convert PIL Image to OpenCV BGR
    frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    out.write(frame)

out.release()
print(f"SUCCESS! Created developer showreel video at {video_path} ({os.path.getsize(video_path)} bytes)")
