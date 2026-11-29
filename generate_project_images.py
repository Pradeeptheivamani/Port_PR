import os
from PIL import Image, ImageDraw, ImageFont
import math

os.makedirs('public/assets/images', exist_ok=True)

W, H = 1200, 800

try:
    font_title = ImageFont.truetype("arialbd.ttf", 36)
    font_sub = ImageFont.truetype("arial.ttf", 22)
    font_bold = ImageFont.truetype("arialbd.ttf", 20)
    font_reg = ImageFont.truetype("arial.ttf", 18)
    font_mono = ImageFont.truetype("consola.ttf", 16)
    font_mono_lg = ImageFont.truetype("consolab.ttf", 28)
except:
    font_title = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_reg = ImageFont.load_default()
    font_mono = ImageFont.load_default()
    font_mono_lg = ImageFont.load_default()

def draw_window_chrome(draw, title_text, bg_color=(13, 15, 20)):
    # Base dark window
    draw.rectangle([(0, 0), (W, H)], fill=bg_color)
    # Header bar
    draw.rectangle([(0, 0), (W, 60)], fill=(20, 24, 32))
    draw.line([(0, 60), (W, 60)], fill=(40, 48, 64), width=1)
    # macOS dots
    draw.ellipse([(20, 24), (32, 36)], fill=(255, 95, 86))
    draw.ellipse([(42, 24), (54, 36)], fill=(255, 189, 46))
    draw.ellipse([(64, 24), (76, 36)], fill=(39, 201, 63))
    # Window title
    draw.text((100, 20), title_text, fill=(180, 190, 210), font=font_bold)
    # Status on right
    draw.text((W - 220, 20), "● RUNNING // LOCALHOST", fill=(0, 255, 136), font=font_mono)

# ==================== 1. SUBSAVER MOCKUP ====================
def make_subsaver_image():
    img = Image.new('RGB', (W, H), (10, 12, 16))
    draw = ImageDraw.Draw(img)
    draw_window_chrome(draw, "SubSaver — Subscription & UPI AutoPay Intelligence")
    
    # Sidebar
    draw.rectangle([(0, 60), (220, H)], fill=(16, 20, 28))
    draw.line([(220, 60), (220, H)], fill=(35, 42, 58), width=1)
    
    sidebar_items = ["Dashboard", "Subscriptions", "Calendar View", "Spending Insights", "Plan Optimizer", "Export (.ics / .csv)", "Settings"]
    for idx, item in enumerate(sidebar_items):
        y = 100 + idx * 45
        if idx == 0:
            draw.rectangle([(15, y - 6), (205, y + 26)], fill=(30, 45, 65), outline=(56, 189, 248))
            draw.text((30, y), item, fill=(56, 189, 248), font=font_bold)
        else:
            draw.text((30, y), item, fill=(140, 150, 170), font=font_reg)
            
    # Main Content Area
    # Header banner
    draw.text((250, 90), "Welcome back, Pradeep", fill=(255, 255, 255), font=font_title)
    draw.text((250, 135), "100% Private • LocalStorage v1 • Zero Bank Scrapers • 6 Active AutoPay Mandates", fill=(0, 255, 136), font=font_mono)
    
    # 3 Stat Cards
    cards = [
        ("TOTAL MONTHLY COMMITMENT", "₹ 3,499.00", "+₹149 vs last mo", (56, 189, 248)),
        ("ACTIVE UPI AUTOPAY", "6 Subscriptions", "Next: Netflix in 2d", (255, 189, 46)),
        ("YEARLY OPTIMIZER SAVINGS", "₹ 4,200.00", "Annual plan switches", (0, 255, 136))
    ]
    card_w = (W - 250 - 40 - 40) // 3
    for idx, (title, val, sub, col) in enumerate(cards):
        cx = 250 + idx * (card_w + 20)
        draw.rectangle([(cx, 175), (cx + card_w, 285)], fill=(18, 22, 30), outline=(40, 48, 64))
        draw.text((cx + 18, 192), title, fill=(130, 140, 160), font=font_mono)
        draw.text((cx + 18, 218), val, fill=col, font=font_mono_lg)
        draw.text((cx + 18, 258), sub, fill=(160, 170, 190), font=font_reg)
        
    # Subscription Table / List
    draw.rectangle([(250, 315), (W - 40, H - 40)], fill=(18, 22, 30), outline=(40, 48, 64))
    draw.text((275, 335), "ACTIVE SUBSCRIPTIONS & RENEWALS", fill=(255, 255, 255), font=font_bold)
    
    subs = [
        ("Netflix Premium 4K", "UPI AutoPay (HDFC)", "₹ 649 / mo", "Renews in 2 days (Jan 29)", (255, 95, 86)),
        ("Spotify Family Plan", "UPI AutoPay (GPay)", "₹ 199 / mo", "Renews in 11 days (Feb 7)", (0, 255, 136)),
        ("GitHub Copilot & Pro", "Credit Card", "₹ 820 / mo", "Renews in 14 days (Feb 10)", (56, 189, 248)),
        ("Amazon Prime Video", "Amazon Pay UPI", "₹ 299 / mo", "Renews in 19 days (Feb 15)", (255, 189, 46)),
        ("ChatGPT Plus", "Virtual Card", "₹ 1,999 / mo", "Renews in 26 days (Feb 22)", (168, 85, 247))
    ]
    for idx, (name, pay, price, ren, col) in enumerate(subs):
        sy = 380 + idx * 68
        draw.line([(275, sy - 8), (W - 65, sy - 8)], fill=(30, 36, 48), width=1)
        draw.ellipse([(275, sy + 6), (287, sy + 18)], fill=col)
        draw.text((305, sy), name, fill=(240, 240, 250), font=font_bold)
        draw.text((305, sy + 25), pay, fill=(120, 130, 150), font=font_reg)
        draw.text((W - 320, sy), price, fill=(255, 255, 255), font=font_mono_lg)
        draw.text((W - 320, sy + 28), ren, fill=col, font=font_mono)
        
    img.save('public/assets/images/project_subsaver_real.webp', 'WEBP')
    print("Created project_subsaver_real.webp")

# ==================== 2. SMART INDIA SCHEME MOCKUP ====================
def make_scheme_image():
    img = Image.new('RGB', (W, H), (12, 14, 20))
    draw = ImageDraw.Draw(img)
    draw_window_chrome(draw, "Smart India Scheme Recommendation Engine — Qdrant Vector Semantic AI")
    
    # Top Search Bar
    draw.text((50, 85), "CITIZEN WELFARE SCHEME DISCOVERY", fill=(255, 255, 255), font=font_title)
    draw.text((50, 130), "Semantic Profile Matcher • Qdrant Vector DB • FastAPI • Natural Language Inference", fill=(56, 189, 248), font=font_mono)
    
    # Search Box
    draw.rectangle([(50, 160), (W - 50, 220)], fill=(22, 28, 40), outline=(56, 189, 248), width=2)
    draw.text((75, 178), "🔍 Query: Small farmer, Tamil Nadu, seeking subsidy for solar drip irrigation & seasonal crop credit...", fill=(200, 220, 255), font=font_reg)
    draw.rectangle([(W - 200, 170), (W - 65, 210)], fill=(56, 189, 248))
    draw.text((W - 180, 180), "Vector Search", fill=(0, 0, 0), font=font_bold)
    
    # Matched Results Grid
    results = [
        ("PM-KISAN SAMMAN NIDHI", "96.8% MATCH (QDRANT VECTOR)", "₹6,000 / year direct benefit transfer for eligible landholding farmer families.", "Agriculture & Farmers Welfare", (0, 255, 136)),
        ("PM KRISHI SINCHAYEE YOJANA", "94.2% MATCH (SEMANTIC SIMILARITY)", "Micro-irrigation & precision water management subsidy covering up to 55% equipment cost.", "Water Resources & Rural", (56, 189, 248)),
        ("KISAN CREDIT CARD (KCC) SCHEME", "91.5% MATCH (PROFILE ELIGIBLE)", "Concessional institutional credit at 4% effective interest rate for seasonal agriculture inputs.", "NABARD & Banking", (255, 189, 46))
    ]
    for idx, (title, score, desc, cat, col) in enumerate(results):
        ry = 245 + idx * 165
        draw.rectangle([(50, ry), (W - 50, ry + 145)], fill=(18, 22, 32), outline=(40, 50, 70))
        draw.rectangle([(50, ry), (60, ry + 145)], fill=col)
        draw.text((80, ry + 18), title, fill=(255, 255, 255), font=font_title)
        draw.rectangle([(W - 380, ry + 18), (W - 75, ry + 48)], fill=(30, 40, 58), outline=col)
        draw.text((W - 365, ry + 24), score, fill=col, font=font_mono)
        draw.text((80, ry + 65), desc, fill=(200, 210, 230), font=font_reg)
        draw.text((80, ry + 105), f"Category: {cat} • Verified against 2026 Central Database", fill=(130, 140, 160), font=font_mono)
        
    img.save('public/assets/images/project_scheme_real.webp', 'WEBP')
    print("Created project_scheme_real.webp")

# ==================== 3. AGRINOVA MOCKUP ====================
def make_agrinova_image():
    img = Image.new('RGB', (W, H), (10, 16, 14))
    draw = ImageDraw.Draw(img)
    draw_window_chrome(draw, "AgriNova — Deep Learning CNN Plant Disease Detection Platform")
    
    # Title
    draw.text((50, 85), "AGRINOVA // LEAF PATHOLOGY INFERENCE", fill=(255, 255, 255), font=font_title)
    draw.text((50, 130), "Real-Time Crop Health Diagnostics • Mobile & Web Computer Vision • Remedy Generation", fill=(0, 255, 136), font=font_mono)
    
    # Split view: Left Leaf Image Simulation, Right Diagnostics Card
    # Left Leaf Image Frame
    draw.rectangle([(50, 165), (550, H - 50)], fill=(16, 26, 22), outline=(35, 60, 50))
    # Draw simulated leaf contour
    draw.text((70, 185), "CAMERA FEED / LEAF SCAN", fill=(0, 255, 136), font=font_mono)
    # Simulated bounding box
    draw.rectangle([(120, 230), (480, 590)], outline=(255, 95, 86), width=3)
    draw.rectangle([(120, 230), (320, 260)], fill=(255, 95, 86))
    draw.text((128, 236), "APPLE SCAB (98.6%)", fill=(255, 255, 255), font=font_bold)
    # Target crosshairs
    draw.line([(300, 390), (300, 430)], fill=(255, 95, 86), width=2)
    draw.line([(280, 410), (320, 410)], fill=(255, 95, 86), width=2)
    draw.text((120, 620), "TensorFlow MobileNetV3 • Latency: 42ms • Resolution: 512x512", fill=(120, 160, 140), font=font_mono)
    
    # Right Diagnostic Results
    draw.rectangle([(580, 165), (W - 50, H - 50)], fill=(16, 24, 20), outline=(35, 60, 50))
    draw.text((610, 195), "PATHOLOGY REPORT", fill=(255, 255, 255), font=font_title)
    draw.text((610, 245), "Infection Detected: Apple Scab (Venturia inaequalis)", fill=(255, 95, 86), font=font_bold)
    
    # Confidence Bar
    draw.text((610, 285), "Model Confidence: 98.6%", fill=(0, 255, 136), font=font_mono)
    draw.rectangle([(610, 310), (W - 90, 325)], fill=(30, 45, 40))
    draw.rectangle([(610, 310), (int(610 + (W - 700) * 0.986), 325)], fill=(0, 255, 136))
    
    # Treatment Guidelines
    draw.text((610, 360), "RECOMMENDED REMEDY & TREATMENT:", fill=(255, 255, 255), font=font_bold)
    remedies = [
        "1. Apply organic copper fungicide spray within 48 hours of infection detection.",
        "2. Prune heavily shaded inner canopy branches to increase airflow and reduce moisture.",
        "3. Rake and compost fallen infected leaves to halt fungal ascospore dissemination.",
        "4. Schedule follow-up scan in 7 days via AgriNova web platform."
    ]
    for idx, r in enumerate(remedies):
        draw.text((610, 400 + idx * 45), r, fill=(200, 220, 210), font=font_reg)
        
    draw.rectangle([(610, 610), (850, 660)], fill=(0, 255, 136))
    draw.text((645, 625), "EXPORT REPORT (PDF)", fill=(0, 0, 0), font=font_bold)
    
    img.save('public/assets/images/project_agrinova_real.webp', 'WEBP')
    print("Created project_agrinova_real.webp")

# ==================== 4. AI GRIEVANCE MOCKUP ====================
def make_grievance_image():
    img = Image.new('RGB', (W, H), (14, 14, 18))
    draw = ImageDraw.Draw(img)
    draw_window_chrome(draw, "AI Grievance Management System — Automated Triage & Microservices Dispatch")
    
    draw.text((50, 85), "MUNICIPAL GRIEVANCE DISPATCH PORTAL", fill=(255, 255, 255), font=font_title)
    draw.text((50, 130), "Natural Language Processing Triage • Severity Scoring • Microservices Routing", fill=(234, 179, 8), font=font_mono)
    
    # 4 Metric Boxes
    stats = [
        ("TOTAL ACTIVE TICKETS", "1,248", "94% resolved in SLA"),
        ("HIGH SEVERITY ALERTS", "14", "Immediate field dispatch"),
        ("AVG RESOLUTION TIME", "4.2 hrs", "-38% latency reduction"),
        ("NLP ACCURACY", "97.3%", "Topic & department match")
    ]
    for idx, (lbl, val, sub) in enumerate(stats):
        bx = 50 + idx * 280
        draw.rectangle([(bx, 165), (bx + 260, 260)], fill=(22, 22, 30), outline=(45, 45, 60))
        draw.text((bx + 15, 180), lbl, fill=(140, 140, 160), font=font_mono)
        draw.text((bx + 15, 205), val, fill=(255, 255, 255), font=font_title)
        draw.text((bx + 15, 238), sub, fill=(234, 179, 8), font=font_reg)
        
    # Queue List
    draw.rectangle([(50, 280), (W - 50, H - 40)], fill=(20, 20, 28), outline=(45, 45, 60))
    draw.text((75, 305), "REAL-TIME TRIAGE STREAM (MICROSERVICES EVENT BUS)", fill=(255, 255, 255), font=font_bold)
    
    tickets = [
        ("TKT-8942", "Water pipeline burst causing road cave-in on Sector 4 Main Road", "HIGH SEVERITY (0.94)", "Dept: Water Infrastructure", (255, 95, 86)),
        ("TKT-8941", "Streetlights non-operational for 3 consecutive days in Ward 12", "MED SEVERITY (0.58)", "Dept: Electrical Maintenance", (234, 179, 8)),
        ("TKT-8940", "Public park bench vandalism and broken fence near school zone", "LOW SEVERITY (0.24)", "Dept: Parks & Recreation", (0, 255, 136)),
        ("TKT-8939", "Garbage collection delayed by 24 hours on North Street corner", "MED SEVERITY (0.61)", "Dept: Sanitation & Waste", (234, 179, 8))
    ]
    for idx, (tkt, desc, sev, dept, col) in enumerate(tickets):
        ty = 350 + idx * 85
        draw.line([(75, ty - 6), (W - 75, ty - 6)], fill=(35, 35, 50), width=1)
        draw.rectangle([(75, ty), (185, ty + 28)], fill=(30, 30, 45))
        draw.text((90, ty + 5), tkt, fill=(56, 189, 248), font=font_mono)
        draw.text((210, ty + 5), desc, fill=(240, 240, 255), font=font_bold)
        draw.rectangle([(W - 320, ty), (W - 85, ty + 28)], fill=(30, 30, 45), outline=col)
        draw.text((W - 305, ty + 6), sev, fill=col, font=font_mono)
        draw.text((210, ty + 38), f"Automated Routing: {dept} • Latency: 110ms • MongoDB Status: Dispatched", fill=(130, 135, 155), font=font_mono)
        
    img.save('public/assets/images/project_grievance_real.webp', 'WEBP')
    print("Created project_grievance_real.webp")

# ==================== 5. LEETCODE TRACKER MOCKUP ====================
def make_leetcode_image():
    img = Image.new('RGB', (W, H), (14, 16, 20))
    draw = ImageDraw.Draw(img)
    draw_window_chrome(draw, "LeetCode Tracker — Algorithmic Performance & Analytics")
    
    draw.text((50, 85), "PRADEEP T // LEETCODE ANALYTICS", fill=(255, 255, 255), font=font_title)
    draw.text((50, 130), "Profile: leetcode.com/u/Pradeep182838 • 400+ Problems Solved • DSA Progress Engine", fill=(255, 161, 22), font=font_mono)
    
    # Left Big Counter Box
    draw.rectangle([(50, 165), (420, H - 50)], fill=(20, 24, 32), outline=(45, 55, 75))
    draw.text((80, 200), "TOTAL SOLVED", fill=(140, 150, 170), font=font_mono)
    draw.text((80, 235), "400+", fill=(255, 161, 22), font=ImageFont.truetype("arialbd.ttf", 64) if hasattr(font_title, 'size') else font_title)
    draw.text((80, 320), "ACCEPTANCE RATE: 68.4%", fill=(0, 255, 136), font=font_bold)
    
    # Difficulty Breakdown
    diffs = [
        ("Easy", "140 / 800", (0, 184, 163), 0.35),
        ("Medium", "210 / 1700", (255, 192, 30), 0.52),
        ("Hard", "50+ / 700", (255, 55, 95), 0.13)
    ]
    for idx, (d_name, d_count, d_col, pct) in enumerate(diffs):
        dy = 370 + idx * 75
        draw.text((80, dy), d_name, fill=d_col, font=font_bold)
        draw.text((320, dy), d_count, fill=(180, 190, 210), font=font_mono)
        draw.rectangle([(80, dy + 28), (390, dy + 38)], fill=(35, 42, 56))
        draw.rectangle([(80, dy + 28), (int(80 + 310 * pct), dy + 38)], fill=d_col)
        
    draw.rectangle([(80, 620), (390, 670)], fill=(255, 161, 22))
    draw.text((120, 635), "VIEW PROFILE ↗", fill=(0, 0, 0), font=font_bold)
    
    # Right Heatmap & Topics Box
    draw.rectangle([(450, 165), (W - 50, H - 50)], fill=(20, 24, 32), outline=(45, 55, 75))
    draw.text((480, 195), "SUBMISSION ACTIVITY & TOPIC PROFICIENCY", fill=(255, 255, 255), font=font_title)
    
    # Heatmap grid simulation
    draw.text((480, 245), "Yearly Submission Consistency (400+ Total Submissions):", fill=(140, 150, 170), font=font_reg)
    for row in range(7):
        for col in range(26):
            hx = 480 + col * 24
            hy = 280 + row * 24
            # simulate activity
            val = (row * col + col * 3) % 5
            if val == 0: fill_c = (25, 30, 40)
            elif val == 1: fill_c = (0, 70, 45)
            elif val == 2: fill_c = (0, 120, 75)
            elif val == 3: fill_c = (0, 180, 110)
            else: fill_c = (0, 255, 136)
            draw.rectangle([(hx, hy), (hx + 18, hy + 18)], fill=fill_c, outline=(30, 36, 48))
            
    # Topics
    draw.text((480, 480), "CORE MASTERY TOPICS:", fill=(255, 255, 255), font=font_bold)
    topics = [
        "Binary Search (95%)", "Dynamic Programming (88%)", "Graph Algorithms & BFS/DFS (92%)",
        "Trees & Tries (90%)", "Backtracking & Recursion (85%)", "System Design & Caching (89%)"
    ]
    for idx, t in enumerate(topics):
        tx = 480 + (idx % 2) * 320
        ty = 520 + (idx // 2) * 50
        draw.rectangle([(tx, ty), (tx + 300, ty + 38)], fill=(28, 34, 46), outline=(50, 60, 80))
        draw.text((tx + 15, ty + 10), t, fill=(220, 230, 250), font=font_mono)
        
    img.save('public/assets/images/project_leetcode_real.webp', 'WEBP')
    print("Created project_leetcode_real.webp")

make_subsaver_image()
make_scheme_image()
make_agrinova_image()
make_grievance_image()
make_leetcode_image()
print("ALL 5 REAL PROJECT IMAGES CREATED SUCCESSFULLY!")
