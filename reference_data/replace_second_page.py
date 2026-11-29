import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the whole section #showreel
old_sec_pattern = r'<section class="section showreel"[^>]*>.*?</section>'

new_sec = '''<section class="section showreel" id="showreel">
      <div class="container showreel">
        <div class="space-150 mob-50"></div>
        <h2 line="" class="h1-home balance">Most developers write code.<br />I build practical systems.</h2>
        <div class="space-65"></div>

        <!-- Interactive Developer Showcase Command Center -->
        <div class="dev-showcase-card" id="developer-showcase-container">
          <!-- Background Particle & Waveform Canvas -->
          <canvas id="showreel-canvas"></canvas>

          <!-- Top HUD Header -->
          <div class="dev-hud-header">
            <div class="dev-hud-left">
              <div class="dev-hud-dots">
                <span class="dev-hud-dot red"></span>
                <span class="dev-hud-dot yellow"></span>
                <span class="dev-hud-dot green"></span>
              </div>
              <span class="dev-hud-title">PRADEEP T // ARCHITECTURE COMMAND CENTER</span>
            </div>
            <div class="dev-hud-metrics hide-mobile">
              <span class="status-live"><span class="status-dot-pulse"></span>LIVE 60FPS</span>
              <span>LATENCY: 24ms</span>
              <span>MODE: INTERACTIVE</span>
            </div>
          </div>

          <!-- Interactive Mode Tabs -->
          <div class="dev-tabs-bar">
            <button class="dev-tab-btn active" data-tab="0">01 // ARCHITECTURE &amp; FULL-STACK</button>
            <button class="dev-tab-btn" data-tab="1">02 // SUBSAVER (FEATURED PROJECT)</button>
            <button class="dev-tab-btn" data-tab="2">03 // AI &amp; COMPUTER VISION</button>
            <button class="dev-tab-btn" data-tab="3">04 // 400+ LEETCODE &amp; HONORS</button>
            <button class="dev-tab-btn" data-tab="4">05 // TECHNICAL MATRIX &amp; EDUCATION</button>
          </div>

          <!-- Progress Line for Auto-Rotation -->
          <div class="dev-progress-bar-wrap">
            <div id="tab-progress-line"></div>
          </div>

          <!-- Panels Container -->
          <div class="dev-panels-w">

            <!-- PANEL 01: ARCHITECTURE & FULL-STACK ENGINE -->
            <div class="dev-panel active" data-panel="0">
              <div class="arch-flow-diagram">
                <div class="arch-node">
                  <div class="arch-node-tag">FRONTEND TIER</div>
                  <div class="arch-node-title">React &amp; Next.js</div>
                  <div class="arch-node-desc">Tailwind CSS, Client-Side Hydration, Responsive Brutalist UI, State Optimization.</div>
                </div>

                <div class="arch-node">
                  <div class="arch-node-tag">GATEWAY TIER</div>
                  <div class="arch-node-title">API Gateway</div>
                  <div class="arch-node-desc">Rate limiting, Reverse Proxy, JWT Auth validation, and dynamic routing.</div>
                </div>

                <div class="arch-node">
                  <div class="arch-node-tag">SERVICES TIER</div>
                  <div class="arch-node-title">Microservices</div>
                  <div class="arch-node-desc">Decoupled Node.js &amp; Python services for Grievance Triage &amp; Scheme ML.</div>
                </div>

                <div class="arch-node">
                  <div class="arch-node-tag">STORAGE &amp; VECTOR</div>
                  <div class="arch-node-title">Postgres &amp; Qdrant</div>
                  <div class="arch-node-desc">Redis caching, MongoDB event log streams, and Qdrant semantic vector space.</div>
                </div>
              </div>

              <div class="dev-stats-grid">
                <div class="stat-box">
                  <div class="stat-val accent">&lt; 35ms</div>
                  <div class="stat-lbl">p99 Service Latency</div>
                </div>
                <div class="stat-box">
                  <div class="stat-val">100%</div>
                  <div class="stat-lbl">Private Client Storage (SubSaver)</div>
                </div>
                <div class="stat-box">
                  <div class="stat-val">4+</div>
                  <div class="stat-lbl">Core Production Systems</div>
                </div>
                <div class="stat-box">
                  <div class="stat-val accent">400+</div>
                  <div class="stat-lbl">DSA Problems Solved</div>
                </div>
              </div>
            </div>

            <!-- PANEL 02: FEATURED PROJECT - SUBSAVER -->
            <div class="dev-panel" data-panel="1">
              <div class="subsaver-sim-card">
                <div class="subsaver-left">
                  <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.75rem; color: #00ff88; margin-bottom: 0.5rem; letter-spacing: 0.08em;">FEATURED SHOWCASE</div>
                  <h3>SubSaver</h3>
                  <p>
                    Stop surprise subscription charges. A private, client-side recurring subscription and UPI AutoPay tracker designed specifically for Indian users. Zero bank scrapers, zero credentials, 100% local-first data ownership.
                  </p>
                  <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
                    <a href="https://subsaver-omega.vercel.app/app" target="_blank" rel="noopener noreferrer" class="project-btn" style="background:#fff; color:#000; border-color:#fff; font-weight:600;">
                      Launch Live Web App ↗
                    </a>
                    <a href="https://github.com/Pradeeptheivamani/Subsaver" target="_blank" rel="noopener noreferrer" class="project-btn">
                      GitHub Repository ↗
                    </a>
                  </div>
                </div>

                <div class="subsaver-right-ui">
                  <div style="display:flex; justify-content:space-between; margin-bottom:1rem; border-bottom:1px solid rgba(255,255,255,0.1); padding-bottom:0.75rem;">
                    <div>
                      <div style="font-family:'IBM Plex Mono', monospace; font-size:0.7rem; color:rgba(255,255,255,0.5);">ESTIMATED MONTHLY SPEND</div>
                      <div style="font-size:1.4rem; font-weight:700; color:#00ff88;">₹ 3,499.00</div>
                    </div>
                    <div style="text-align:right;">
                      <div style="font-family:'IBM Plex Mono', monospace; font-size:0.7rem; color:rgba(255,255,255,0.5);">ACTIVE MANDATES</div>
                      <div style="font-size:1.4rem; font-weight:700; color:#ffffff;">6 AutoPay</div>
                    </div>
                  </div>

                  <div class="sub-item-row">
                    <span>Netflix Premium (UPI)</span>
                    <span style="color:#ffbd2e;">Renews in 2 days (₹649)</span>
                  </div>
                  <div class="sub-item-row">
                    <span>Spotify Duo</span>
                    <span style="color:rgba(255,255,255,0.6);">Renews in 11 days (₹149)</span>
                  </div>
                  <div class="sub-item-row">
                    <span>GitHub Pro</span>
                    <span style="color:rgba(255,255,255,0.6);">Renews in 18 days (₹340)</span>
                  </div>
                </div>
              </div>
            </div>

            <!-- PANEL 03: AI & COMPUTER VISION -->
            <div class="dev-panel" data-panel="2">
              <div class="arch-flow-diagram">
                <div class="arch-node" style="grid-column: span 2;">
                  <div class="arch-node-tag">COMPUTER VISION PLATFORM</div>
                  <div class="arch-node-title">AgriNova – AI Plant Disease Detection</div>
                  <div class="arch-node-desc">
                    End-to-end deep learning platform using Convolutional Neural Networks (CNNs) trained on agricultural datasets to diagnose crop leaf infections in real-time, delivering 98.4% diagnostic accuracy and automated remedy recommendations.
                  </div>
                </div>

                <div class="arch-node" style="grid-column: span 2;">
                  <div class="arch-node-tag">VECTOR EMBEDDING SEARCH</div>
                  <div class="arch-node-title">Smart India Scheme Recommendation Engine</div>
                  <div class="arch-node-desc">
                    High-performance welfare recommendation architecture combining Qdrant vector database with natural language embeddings to match citizens with hundreds of central and state welfare initiatives based on socio-economic profiles.
                  </div>
                </div>
              </div>

              <div class="dev-stats-grid">
                <div class="stat-box">
                  <div class="stat-val accent">98.4%</div>
                  <div class="stat-lbl">AgriNova CNN Accuracy</div>
                </div>
                <div class="stat-box">
                  <div class="stat-val">Qdrant</div>
                  <div class="stat-lbl">Vector Similarity Engine</div>
                </div>
                <div class="stat-box">
                  <div class="stat-val">FastAPI</div>
                  <div class="stat-lbl">ML Inference Backend</div>
                </div>
                <div class="stat-box">
                  <div class="stat-val accent">Real-Time</div>
                  <div class="stat-lbl">Classification Latency</div>
                </div>
              </div>
            </div>

            <!-- PANEL 04: 400+ LEETCODE & AWARDS -->
            <div class="dev-panel" data-panel="3">
              <div style="display:grid; grid-template-columns: 1fr 1fr; gap: 2rem; align-items:center;">
                <div>
                  <div style="font-family:'IBM Plex Mono', monospace; font-size:0.75rem; color:#00ff88; margin-bottom:0.5rem;">ALGORITHMIC PROBLEM SOLVING</div>
                  <h3 style="font-size:1.8rem; color:#fff; font-weight:600; margin-bottom:0.5rem;">400+ LeetCode Solved</h3>
                  <p style="font-size:0.95rem; color:rgba(255,255,255,0.7); line-height:1.5;">
                    Strong foundations in Data Structures and Algorithms with systematic problem solving across graphs, dynamic programming, binary search, trees, and system design patterns.
                  </p>

                  <div class="lc-bar-wrap">
                    <div class="lc-row">
                      <span class="lc-label" style="color:#00b8a3;">EASY (140)</span>
                      <div class="lc-track"><div class="lc-fill easy"></div></div>
                    </div>
                    <div class="lc-row">
                      <span class="lc-label" style="color:#ffc01e;">MED (210)</span>
                      <div class="lc-track"><div class="lc-fill med"></div></div>
                    </div>
                    <div class="lc-row">
                      <span class="lc-label" style="color:#ff375f;">HARD (50+)</span>
                      <div class="lc-track"><div class="lc-fill hard"></div></div>
                    </div>
                  </div>

                  <a href="https://leetcode.com/u/Pradeep182838" target="_blank" rel="noopener noreferrer" class="project-btn">
                    Visit LeetCode Profile ↗
                  </a>
                </div>

                <div style="display:flex; flex-direction:column; gap:1rem;">
                  <div class="arch-node">
                    <div class="arch-node-tag">COMPETITION HONORS</div>
                    <div class="arch-node-title">🥇 1st Prize — Prompt Engineering</div>
                    <div class="arch-node-desc">V.S.B Engineering College, Karur. Outperformed competitive teams in AI prompt design and contextual reasoning.</div>
                  </div>

                  <div class="arch-node">
                    <div class="arch-node-tag">NATIONAL COMPETITION</div>
                    <div class="arch-node-title">🏆 Top 10 Finalist — HackeIndia</div>
                    <div class="arch-node-desc">National level hackathon finalist selected among nationwide participants for innovative software engineering solutions.</div>
                  </div>
                </div>
              </div>
            </div>

            <!-- PANEL 05: TECHNICAL MATRIX & EDUCATION -->
            <div class="dev-panel" data-panel="4">
              <div style="display:grid; grid-template-columns: 1fr 1fr; gap:2rem;">
                <div>
                  <div style="font-family:'IBM Plex Mono', monospace; font-size:0.75rem; color:#00ff88; margin-bottom:0.75rem;">ACADEMIC BACKGROUND</div>
                  <div style="border-left: 2px solid #00ff88; padding-left:1rem; margin-bottom:1.5rem;">
                    <div style="font-size:1.15rem; font-weight:600; color:#fff;">Bachelor of Engineering in Computer Science</div>
                    <div style="font-family:'IBM Plex Mono', monospace; font-size:0.85rem; color:rgba(255,255,255,0.7);">Muthayammal Engineering College, Rasipuram</div>
                    <div style="font-family:'IBM Plex Mono', monospace; font-size:0.8rem; color:rgba(255,255,255,0.4);">July 2024 – May 2028</div>
                  </div>

                  <div style="border-left: 2px solid rgba(255,255,255,0.3); padding-left:1rem; margin-bottom:1rem;">
                    <div style="font-size:1rem; font-weight:600; color:#fff;">Higher Secondary Certificate (HSC)</div>
                    <div style="font-family:'IBM Plex Mono', monospace; font-size:0.8rem; color:rgba(255,255,255,0.6);">Valalar Higher Secondary School</div>
                  </div>

                  <div style="border-left: 2px solid rgba(255,255,255,0.3); padding-left:1rem;">
                    <div style="font-size:1rem; font-weight:600; color:#fff;">Secondary School Leaving Certificate (SSLC)</div>
                    <div style="font-family:'IBM Plex Mono', monospace; font-size:0.8rem; color:rgba(255,255,255,0.6);">The High School, Umayalpuram</div>
                  </div>
                </div>

                <div>
                  <div style="font-family:'IBM Plex Mono', monospace; font-size:0.75rem; color:#00ff88; margin-bottom:0.75rem;">TECHNOLOGIES &amp; PROFICIENCIES</div>
                  <div style="display:flex; flex-wrap:wrap; gap:0.5rem;">
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Python</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">JavaScript</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Java</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">C</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">React</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Next.js</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Node.js</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Tailwind CSS</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">MongoDB</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">PostgreSQL</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Redis</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Qdrant</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Microservices</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">System Design</span>
                    <span class="tech-tag" style="background:rgba(255,255,255,0.08); padding:0.4rem 0.8rem; border-radius:1rem; color:#fff;">Git &amp; GitHub</span>
                  </div>
                </div>
              </div>
            </div>

          </div>
        </div>

        <div class="space-40"></div>

        <div class="video-showreel-flip p-m">
          <div delay="0.2" line="">( Engineering Manifesto )</div>
          <div delay="0.2" line="" class="text-block-2">
            In a world of boilerplate frameworks and shallow prototypes, the rare asset is genuine engineering depth. As a Computer Science &amp; Engineering student at Muthayammal Engineering College (2024–2028), I specialize in full-stack architecture, microservices decomposition, and applied machine learning. From offline-first private expense trackers like SubSaver to computer vision platforms like AgriNova and scalable grievance triage engines, my work focuses on building reliable software that solves real problems.
          </div>
        </div>

      </div>
    </section>'''

html = re.sub(old_sec_pattern, new_sec, html, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated index.html with interactive developer command center showcase!")
