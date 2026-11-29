import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old_showreel_pattern = r'<section class="section showreel">.*?</section>'

new_showreel = '''<section class="section showreel" id="showreel">
      <div class="container showreel">
        <div class="space-150 mob-50"></div>
        <h2 line="" class="h1-home balance">Most developers write code.<br />I build practical systems.</h2>
        <div class="space-65"></div>

        <!-- Interactive Developer Video Showcase -->
        <div class="video-showreel-w">
          <div class="video-showreel-full-w" id="developer-video-container">
            <div class="showreel-overlay-hud">
              <div class="hud-left">
                <span class="hud-status-dot"></span>
                <span>PRADEEP T // ARCHITECTURE REEL [1080P]</span>
              </div>
              <div class="hud-left hide-mobile">
                <span>VERIFIED RESUME &amp; PROJECTS</span>
              </div>
            </div>

            <video id="developer-video" src="/assets/videos/developer_showreel.mp4" autoplay loop muted playsinline class="showreel-light developer-video"></video>

            <button class="video-play-toggle-btn" id="video-toggle-btn" aria-label="Toggle Play Pause">
              PAUSE ❚❚
            </button>
          </div>

          <!-- Interactive Chapter Navigation Pills -->
          <div class="showreel-chapters-w" id="video-chapters">
            <button class="showreel-chapter-btn active" data-time="0.0">01 // INTRO HUD</button>
            <button class="showreel-chapter-btn" data-time="2.33">02 // SUBSAVER (FEATURED)</button>
            <button class="showreel-chapter-btn" data-time="4.66">03 // AI &amp; AGRINOVA</button>
            <button class="showreel-chapter-btn" data-time="7.00">04 // MICROSERVICES</button>
            <button class="showreel-chapter-btn" data-time="9.33">05 // 400+ LEETCODE</button>
            <button class="showreel-chapter-btn" data-time="11.66">06 // TECH MATRIX</button>
          </div>

          <div class="space-40"></div>

          <div class="video-showreel-flip p-m">
            <div delay="0.2" line="">( Engineering Manifesto )</div>
            <div delay="0.2" line="" class="text-block-2">
              In a world of boilerplate frameworks and shallow prototypes, the rare asset is genuine engineering depth. As a Computer Science &amp; Engineering student at Muthayammal Engineering College (2024–2028), I specialize in full-stack architecture, microservices decomposition, and applied machine learning. From offline-first private expense trackers like SubSaver to computer vision platforms like AgriNova and scalable grievance triage engines, my work focuses on building reliable software that solves real problems.
            </div>
          </div>
        </div>
      </div>
    </section>'''

html = re.sub(old_showreel_pattern, new_showreel, html, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated index.html with interactive developer showreel video!")
