import re

with open('brand_svg_0_nav-logo.svg', 'r', encoding='utf-8') as f:
    nav_svg = f.read()

with open('brand_svg_2_nothin-hero-svg.svg', 'r', encoding='utf-8') as f:
    hero_svg = f.read()

with open('brand_svg_3_footer-nothin-svg.svg', 'r', encoding='utf-8') as f:
    footer_svg = f.read()

html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Pradeep T — Student Software Developer | Portfolio</title>
  <meta name="description" content="Portfolio of Pradeep T — Computer Science & Engineering student, full-stack developer, and system designer. Recreated with faithful fidelity to noth.in design language." />
  
  <link rel="icon" type="image/svg+xml" href="/assets/images/star.webp" />
  
  <!-- IBM Plex Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet" />
  
  <link rel="stylesheet" href="/src/styles/main.css" />
</head>
<body>

  <!-- ======================== PRELOADER ======================== -->
  <div class="loader">
    <div class="loader-c">
      <div class="fake-top-loader">
        <div>PRADEEP T — PORTFOLIO 2026</div>
      </div>
      <div class="loader-anim">
        <svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 99 120" fill="none" class="n-load">
          <path d="M97.5773 0C98.5258 0 99 0.474199 99 1.42259V118.577C99 119.526 98.5258 120 97.5773 120H73.2249C72.6669 120 72.2764 119.805 72.0533 119.414L31.3821 62.3431C30.9358 61.7852 30.3779 61.6178 29.7084 61.841C29.0389 62.0084 28.7041 62.4547 28.7041 63.1799L29.2899 118.494C29.2899 119.498 28.8157 120 27.8673 120H1.50634C0.502113 120 0 119.526 0 118.577V1.42259C0 0.474199 0.502113 0 1.50634 0H25.5241C26.082 0 26.5004 0.223152 26.7794 0.669456L67.6179 62.092C68.0085 62.6499 68.5385 62.8452 69.2079 62.6778C69.9332 62.4547 70.2959 61.9805 70.2959 61.2552L69.7101 1.42259C69.7101 0.474199 70.1843 0 71.1327 0H97.5773Z" fill="currentColor"></path>
        </svg>
        <div class="loader-img-w">
          <img class="loader-img star" src="/assets/images/star.webp" alt="3D Chrome Star" />
          <img class="loader-img coeur" src="/assets/images/coeur.webp" alt="Heart Bubble" />
          <img class="loader-img bonbon" src="/assets/images/bonbon.webp" alt="Candy" />
          <img class="loader-img chewinggum" src="/assets/images/chewinggum.webp" alt="Bubblegum" />
          <img class="loader-img papier" src="/assets/images/papier.webp" alt="Paper" />
        </div>
      </div>
      <div class="loader-nbr-w">
        <div id="loader-counter">100</div>
      </div>
    </div>
  </div>

  <!-- ======================== NAVIGATION ======================== -->
  <nav class="nav-boiler" delay="1.5" opacity="" no-scroll="">
    <a href="/" aria-current="page" class="nav-logo-wrap w-inline-block w--current" aria-label="Pradeep T Home">
      {nav_svg}
    </a>
    
    <div class="menu_wrapper">
      <a href="#works" class="link-boiler hide-tablet">works</a>
      <a href="#studio" class="link-boiler hide-tablet">about</a>
      <a href="#skills" class="link-boiler hide-tablet">skills</a>
      <a href="#faqs" class="link-boiler hide-tablet">faqs</a>
      <a href="#footer" class="link-boiler hide-tablet">contact</a>
      <button class="menu-btn" id="menu-toggle" aria-label="Toggle Navigation Menu">
        <span class="menu-btn-text">menu</span>
      </button>
    </div>
  </nav>

  <!-- Fullscreen Navigation Menu Overlay -->
  <div class="menu-w" id="menu-overlay" style="display: none; opacity: 0;">
    <div class="menu-links-w">
      <a href="#works" class="menu-link-item"><span class="menu-link-idx">01</span><span class="menu-link-txt">WORKS</span></a>
      <a href="#studio" class="menu-link-item"><span class="menu-link-idx">02</span><span class="menu-link-txt">ABOUT</span></a>
      <a href="#skills" class="menu-link-item"><span class="menu-link-idx">03</span><span class="menu-link-txt">SKILLS</span></a>
      <a href="#faqs" class="menu-link-item"><span class="menu-link-idx">04</span><span class="menu-link-txt">FAQS</span></a>
      <a href="#footer" class="menu-link-item"><span class="menu-link-idx">05</span><span class="menu-link-txt">CONTACT</span></a>
    </div>
    <div class="menu-footer-info">
      <div class="menu-socials">
        <a href="https://github.com/Pradeeptheivamani" target="_blank" rel="noopener noreferrer">GITHUB</a>
        <a href="https://www.linkedin.com/in/pradeep-t-7aa684338/" target="_blank" rel="noopener noreferrer">LINKEDIN</a>
        <a href="https://leetcode.com/u/Pradeep182838" target="_blank" rel="noopener noreferrer">LEETCODE</a>
      </div>
      <div class="menu-status">©2026 PRADEEP T — PAPANASAM, TAMIL NADU, INDIA</div>
    </div>
  </div>

  <!-- Custom Floating Mouse Cursor for Works -->
  <div class="cursor-work" id="work-cursor">
    <div class="cursor-badge">
      <span class="cursor-text">EXPLORE</span>
      <div class="cursor-arrow">↗</div>
    </div>
  </div>

  <main class="main-w">

    <!-- ======================== HERO SECTION ======================== -->
    <section class="section-w">
      <div class="section-fake-hero">
        <div class="div-block">
          <div delay="1.5" line="" no-scroll="" class="p-l">
            Student Software Developer.<br />Building resilient systems & practical applications.
          </div>
          <div class="space-24"></div>
          <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
            <a delay="2" opacity="" no-scroll="" href="https://www.linkedin.com/in/pradeep-t-7aa684338/" target="_blank" rel="noopener noreferrer" class="btn black-blend w-inline-block">
              <div class="btn__text"><p class="btn__text-p">connect on linkedin</p></div>
              <div class="arrow-w"><div class="arrow black-blend"><div class="line-arrow"></div><div class="shape-arrow"></div></div></div>
            </a>
            <a delay="2" opacity="" no-scroll="" href="#works" class="btn is--secondary w-inline-block">
              <div class="btn__text"><p class="btn__text-p">view projects ( 05 )</p></div>
              <div class="arrow-w"><div class="arrow"><div class="line-arrow"></div><div class="shape-arrow"></div></div></div>
            </a>
          </div>
        </div>

        <div class="link-hero-bottom-w">
          <h1 delay="1.5" line="" no-scroll="" class="h1">Student Software Developer in Papanasam, TN, India</h1>
          <div delay="1.5" opacity="" no-scroll="" class="link-hero-lang-w">
            <div class="link-hero-w">
              <a href="https://github.com/Pradeeptheivamani" target="_blank" rel="noopener noreferrer" class="link w-inline-block"><div>GitHub</div></a>
              <span class="link pointer-none">/</span>
              <a href="https://www.linkedin.com/in/pradeep-t-7aa684338/" target="_blank" rel="noopener noreferrer" class="link w-inline-block"><div>LinkedIn</div></a>
              <span class="link pointer-none">/</span>
              <a href="https://leetcode.com/u/Pradeep182838" target="_blank" rel="noopener noreferrer" class="link w-inline-block"><div>LeetCode</div></a>
            </div>
            <div class="lang-wrapper">
              <span style="font-family: 'IBM Plex Mono', monospace; font-size: 0.75rem; color: #000; letter-spacing: 0.05em; display: inline-flex; align-items: center; gap: 0.4rem;">
                <span style="display:inline-block; width: 6px; height: 6px; border-radius: 50%; background: #00bb55; animation: pulse 2s infinite;"></span>
                OPEN TO WORK
              </span>
            </div>
          </div>
        </div>
      </div>

      <!-- Giant Hero Typography -->
      <div class="section hero-home">
        <div class="video-hero-bg">
          <img src="/assets/images/hero_bg.webp" alt="Perspective Background" style="width: 100%; height: 100%; object-fit: cover; opacity: 0.4;" />
        </div>
        <div class="container hero-home">
          <div class="nothin-hero-w">
            {hero_svg}
          </div>
        </div>
      </div>
    </section>

    <!-- ======================== SHOWREEL & MANIFESTO ======================== -->
    <section class="section showreel">
      <div class="container showreel">
        <div class="space-150 mob-50"></div>
        <h2 line="" class="h1-home balance">Most developers write code.<br />I prefer practical systems.</h2>
        <div class="space-65"></div>
        <div class="video-showreel-w">
          <div class="video-showreel-full-w">
            <video src="/assets/videos/showreel.mp4" autoplay loop muted playsinline crossorigin="anonymous" class="showreel-light"></video>
          </div>
          <div class="video-showreel-flip p-m">
            <div delay="0.2" line="">( The Philosophy )</div>
            <div delay="0.2" line="" class="text-block-2">
              In a world of infinite tools and boilerplate, the rare thing is engineering depth. Computer Science and Engineering student with strong problem-solving skills and a solid foundation in full-stack development, system design, and software engineering. Practical code solves real challenges, solid architecture scales seamlessly, and purposeful software improves everyday life.
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ======================== WORKS / PROJECTS SECTION ======================== -->
    <section id="works" class="section works">
      <div class="container works">
        
        <!-- Sticky Animated WORKS Wordmark Header -->
        <div class="works-word-w">
          <div class="div-block-2">
            <div class="works-word-block-state1"><div class="works-word">w</div></div>
            <div class="works-word-block-state1"><div class="works-word o">o</div></div>
            <div class="works-word-block-state1"><div class="works-word r">r</div></div>
            <div class="works-word-block-state1"><div class="works-word k">k</div></div>
            <div class="works-word-block-state1"><div class="works-word">s</div></div>
          </div>
          <div class="div-block-2 hide-tablet">
            <div class="works-word-block-state2"></div>
            <div class="works-word-block-state2"></div>
            <div class="works-word-block-state2"></div>
            <div class="works-word-block-state2"></div>
            <div class="works-word-block-state2"></div>
          </div>
          <div class="nbr-works-w">
            <div class="div-block-3">
              <div>(</div>
              <div id="works-count">05</div>
              <div>)</div>
            </div>
          </div>
        </div>

        <div class="space-100"></div>

        <!-- Project Items List -->
        <div class="work_list_w">
          <div class="work_list">

            <!-- PROJECT 1: SUBSAVER (FEATURED) -->
            <div class="work_item" data-project-idx="01">
              <a href="https://subsaver-omega.vercel.app/app" target="_blank" rel="noopener noreferrer" class="work-link w-inline-block">
                <div class="work-link-inner">
                  <div class="work-meta-left">
                    <span class="work-num">( 01 )</span>
                    <h2 class="title-work">SubSaver <span class="featured-badge">FEATURED PROJECT</span></h2>
                  </div>
                  <div class="work-meta-right">
                    <p class="short-p-work">Stop surprise subscription charges. A 100% private, client-side recurring subscription and UPI AutoPay tracker designed specifically for Indian users.</p>
                    <div class="project-tech-tags">
                      <span class="tech-tag">React</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">Vite</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">Tailwind CSS</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">LocalStorage</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">RFC 5545</span>
                    </div>
                    <div class="project-links" onclick="event.stopPropagation();">
                      <a href="https://subsaver-omega.vercel.app/app" target="_blank" rel="noopener noreferrer" class="project-btn">
                        Live Demo ↗
                      </a>
                      <a href="https://github.com/Pradeeptheivamani/Subsaver" target="_blank" rel="noopener noreferrer" class="project-btn">
                        GitHub Repo ↗
                      </a>
                    </div>
                  </div>
                </div>
                <div class="img-work-w">
                  <img src="/assets/images/vignette_subsaver.webp" alt="SubSaver Preview" class="img-work" />
                </div>
              </a>
            </div>

            <!-- PROJECT 2: SMART INDIA SCHEME -->
            <div class="work_item" data-project-idx="02">
              <div class="work-link w-inline-block">
                <div class="work-link-inner">
                  <div class="work-meta-left">
                    <span class="work-num">( 02 )</span>
                    <h2 class="title-work">Smart India Scheme Recommendation Engine</h2>
                  </div>
                  <div class="work-meta-right">
                    <p class="short-p-work">AI-powered citizen welfare scheme matching engine analyzing user socio-economic profiles, eligibility criteria, and real-time welfare catalogs with semantic search.</p>
                    <div class="project-tech-tags">
                      <span class="tech-tag">Python</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">NLP</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">Qdrant Vector DB</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">FastAPI</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">Machine Learning</span>
                    </div>
                  </div>
                </div>
                <div class="img-work-w">
                  <img src="/assets/images/vignette_scheme.webp" alt="Smart India Scheme Preview" class="img-work" />
                </div>
              </div>
            </div>

            <!-- PROJECT 3: AGRINOVA -->
            <div class="work_item" data-project-idx="03">
              <div class="work-link w-inline-block">
                <div class="work-link-inner">
                  <div class="work-meta-left">
                    <span class="work-num">( 03 )</span>
                    <h2 class="title-work">AgriNova – AI Plant Disease Detection</h2>
                  </div>
                  <div class="work-meta-right">
                    <p class="short-p-work">Computer vision & deep learning platform for real-time agricultural crop disease diagnosis from leaf imagery, providing automated pathology insights and treatment remedies.</p>
                    <div class="project-tech-tags">
                      <span class="tech-tag">Python</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">TensorFlow</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">CNNs</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">Computer Vision</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">REST APIs</span>
                    </div>
                  </div>
                </div>
                <div class="img-work-w">
                  <img src="/assets/images/vignette_agrinova.webp" alt="AgriNova Preview" class="img-work" />
                </div>
              </div>
            </div>

            <!-- PROJECT 4: AI GRIEVANCE MANAGEMENT SYSTEM -->
            <div class="work_item" data-project-idx="04">
              <div class="work-link w-inline-block">
                <div class="work-link-inner">
                  <div class="work-meta-left">
                    <span class="work-num">( 04 )</span>
                    <h2 class="title-work">AI Grievance Management System</h2>
                  </div>
                  <div class="work-meta-right">
                    <p class="short-p-work">Automated citizen complaint triage platform utilizing NLP for topic classification, dynamic priority scoring, and department-level ticket dispatch in municipal administrations.</p>
                    <div class="project-tech-tags">
                      <span class="tech-tag">Node.js</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">Microservices</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">MongoDB</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">NLP</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">System Design</span>
                    </div>
                  </div>
                </div>
                <div class="img-work-w">
                  <img src="/assets/images/vignette_grievance.webp" alt="Grievance Management System Preview" class="img-work" />
                </div>
              </div>
            </div>

            <!-- PROJECT 5: LEETCODE TRACKER -->
            <div class="work_item" data-project-idx="05">
              <a href="https://leetcode.com/u/Pradeep182838" target="_blank" rel="noopener noreferrer" class="work-link w-inline-block">
                <div class="work-link-inner">
                  <div class="work-meta-left">
                    <span class="work-num">( 05 )</span>
                    <h2 class="title-work">LeetCode Tracker</h2>
                  </div>
                  <div class="work-meta-right">
                    <p class="short-p-work">Algorithmic progress and performance analytics engine tracking 400+ solved LeetCode challenges, runtime percentiles, difficulty spreads, and topic mastery trends.</p>
                    <div class="project-tech-tags">
                      <span class="tech-tag">React</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">Node.js</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">GraphQL API</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">Redis</span>
                      <span class="tech-tag">•</span>
                      <span class="tech-tag">DSA</span>
                    </div>
                    <div class="project-links" onclick="event.stopPropagation();">
                      <a href="https://leetcode.com/u/Pradeep182838" target="_blank" rel="noopener noreferrer" class="project-btn">
                        LeetCode Profile ↗
                      </a>
                    </div>
                  </div>
                </div>
                <div class="img-work-w">
                  <img src="/assets/images/vignette_leetcode.webp" alt="LeetCode Tracker Preview" class="img-work" />
                </div>
              </a>
            </div>

          </div>
        </div>

      </div>
    </section>

    <!-- ======================== 3D OBJECTS & PERSPECTIVE INTERLUDE ======================== -->
    <section id="studio-video" class="section video">
      <div class="container">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 2rem; padding: 6rem 0; align-items: center; justify-items: center;">
          <img src="/assets/images/smiley.webp" alt="3D Smiley" style="max-width: 140px; transform: rotate(-10deg);" />
          <img src="/assets/images/cube.webp" alt="3D Chrome Cube" style="max-width: 130px; transform: rotate(15deg);" />
          <img src="/assets/images/piniata.webp" alt="3D Pinata" style="max-width: 150px; transform: rotate(-5deg);" />
          <img src="/assets/images/bouee.webp" alt="3D Float" style="max-width: 140px; transform: rotate(12deg);" />
          <img src="/assets/images/chien.webp" alt="3D Balloon Dog" style="max-width: 150px; transform: rotate(-8deg);" />
        </div>
      </div>
    </section>

    <!-- ======================== STUDIO / ABOUT & TECHNICAL SKILLS ======================== -->
    <section id="studio" class="section info-img">
      <div class="container">
        <div class="space-150 mob-50"></div>
        <div class="p-m">( About Pradeep )</div>
        <div class="space-24"></div>
        <h2 line="" class="h1-home">Systems follow purpose.</h2>
        <div class="space-100"></div>

        <div class="infobusiness-grid" id="skills">
          
          <!-- Left Column -->
          <div class="info-grid-left">
            <div class="p-xl" style="margin-bottom: 2rem; font-weight: 500;">What I build :</div>
            <ul style="list-style: none; display: flex; flex-direction: column; gap: 1.25rem; font-size: 1.5rem; line-height: 1.3;">
              <li style="display: flex; align-items: center; gap: 0.75rem;">
                <span style="font-family: 'IBM Plex Mono', monospace; font-size: 0.9rem; opacity: 0.5;">[01]</span>
                Full-Stack Web Applications
              </li>
              <li style="display: flex; align-items: center; gap: 0.75rem;">
                <span style="font-family: 'IBM Plex Mono', monospace; font-size: 0.9rem; opacity: 0.5;">[02]</span>
                Microservices &amp; REST APIs
              </li>
              <li style="display: flex; align-items: center; gap: 0.75rem;">
                <span style="font-family: 'IBM Plex Mono', monospace; font-size: 0.9rem; opacity: 0.5;">[03]</span>
                Machine Learning &amp; AI Platforms
              </li>
              <li style="display: flex; align-items: center; gap: 0.75rem;">
                <span style="font-family: 'IBM Plex Mono', monospace; font-size: 0.9rem; opacity: 0.5;">[04]</span>
                Scalable System Architectures
              </li>
              <li style="display: flex; align-items: center; gap: 0.75rem;">
                <span style="font-family: 'IBM Plex Mono', monospace; font-size: 0.9rem; opacity: 0.5;">[05]</span>
                Algorithmic Problem Solving
              </li>
            </ul>
            
            <div class="space-100"></div>
            
            <div class="p-xl" style="margin-bottom: 1.5rem; font-weight: 500;">Education :</div>
            <div style="display: flex; flex-direction: column; gap: 1.5rem;">
              <div style="border-left: 2px solid rgba(255,255,255,0.3); padding-left: 1.25rem;">
                <div style="font-size: 1.25rem; font-weight: 600;">Bachelor of Engineering in Computer Science</div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.85rem; opacity: 0.75; margin-top: 0.25rem;">Muthayammal Engineering College, Rasipuram</div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem; opacity: 0.5; margin-top: 0.2rem;">July 2024 – May 2028</div>
              </div>
              
              <div style="border-left: 2px solid rgba(255,255,255,0.3); padding-left: 1.25rem;">
                <div style="font-size: 1.1rem; font-weight: 600;">Higher Secondary Certificate (HSC)</div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.85rem; opacity: 0.75; margin-top: 0.25rem;">Valalar Higher Secondary School</div>
              </div>

              <div style="border-left: 2px solid rgba(255,255,255,0.3); padding-left: 1.25rem;">
                <div style="font-size: 1.1rem; font-weight: 600;">Secondary School Leaving Certificate (SSLC)</div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.85rem; opacity: 0.75; margin-top: 0.25rem;">The High School, Umayalpuram</div>
              </div>
            </div>
          </div>

          <!-- Right Column -->
          <div class="info-grid-right">
            <div class="p-xl" style="margin-bottom: 2rem; font-weight: 500;">Engineering Depth meets Problem Solving.</div>
            <p style="font-size: 1.15rem; line-height: 1.6; opacity: 0.85; margin-bottom: 3rem;">
              Computer Science and Engineering student with strong problem-solving skills and a solid foundation in full-stack development, system design, and software engineering. My focus is on building practical applications that combine intuitive user experiences with high-throughput backend infrastructure.
            </p>

            <div class="p-xl" style="margin-bottom: 1.5rem; font-weight: 500;">Technical Skills Matrix :</div>
            
            <div style="display: flex; flex-direction: column; gap: 1.5rem;">
              <div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.1em; opacity: 0.6; margin-bottom: 0.4rem;">PROGRAMMING LANGUAGES</div>
                <div style="font-size: 1.1rem; font-weight: 500;">C, Python, Java, JavaScript</div>
              </div>

              <div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.1em; opacity: 0.6; margin-bottom: 0.4rem;">FRONTEND DEVELOPMENT</div>
                <div style="font-size: 1.1rem; font-weight: 500;">React, Next.js, Tailwind CSS, HTML5</div>
              </div>

              <div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.1em; opacity: 0.6; margin-bottom: 0.4rem;">BACKEND &amp; ARCHITECTURE</div>
                <div style="font-size: 1.1rem; font-weight: 500;">Node.js, REST APIs, Microservices Architecture, API Gateway, Service Decomposition</div>
              </div>

              <div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.1em; opacity: 0.6; margin-bottom: 0.4rem;">DATABASES &amp; STORAGE</div>
                <div style="font-size: 1.1rem; font-weight: 500;">MongoDB, PostgreSQL, Firebase, Redis</div>
              </div>

              <div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.1em; opacity: 0.6; margin-bottom: 0.4rem;">AI, ML &amp; SYSTEM DESIGN</div>
                <div style="font-size: 1.1rem; font-weight: 500;">Qdrant, Memo, GraphQL API Integration, MCP, Data Structures &amp; Algorithms, OOP, Machine Learning, System Design</div>
              </div>

              <div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.1em; opacity: 0.6; margin-bottom: 0.4rem;">TOOLS &amp; WORKFLOW</div>
                <div style="font-size: 1.1rem; font-weight: 500;">Git, GitHub, VS Code, AI Tools</div>
              </div>
            </div>

            <div class="space-100"></div>

            <div class="p-xl" style="margin-bottom: 1.5rem; font-weight: 500;">Key Honors &amp; Achievements :</div>
            <div style="display: flex; flex-direction: column; gap: 1.25rem;">
              <div style="background: rgba(255,255,255,0.06); padding: 1.25rem 1.5rem; border-radius: 1rem; border: 1px solid rgba(255,255,255,0.1);">
                <div style="font-size: 1.1rem; font-weight: 600;">🥇 1st Prize — Prompt Engineering Competition</div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.85rem; opacity: 0.75; margin-top: 0.3rem;">V.S.B Engineering College, Karur</div>
              </div>

              <div style="background: rgba(255,255,255,0.06); padding: 1.25rem 1.5rem; border-radius: 1rem; border: 1px solid rgba(255,255,255,0.1);">
                <div style="font-size: 1.1rem; font-weight: 600;">🏆 Top 10 Finalist — HackeIndia National Hackathon</div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.85rem; opacity: 0.75; margin-top: 0.3rem;">National Level Hackathon Competition</div>
              </div>

              <div style="background: rgba(255,255,255,0.06); padding: 1.25rem 1.5rem; border-radius: 1rem; border: 1px solid rgba(255,255,255,0.1);">
                <div style="font-size: 1.1rem; font-weight: 600;">⚡ 400+ Problems Solved — LeetCode</div>
                <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.85rem; opacity: 0.75; margin-top: 0.3rem;">
                  <a href="https://leetcode.com/u/Pradeep182838" target="_blank" rel="noopener noreferrer" style="color: #ffffff; text-decoration: underline;">leetcode.com/u/Pradeep182838 ↗</a>
                </div>
              </div>
            </div>

          </div>

        </div>
      </div>
    </section>

    <!-- ======================== GLITCH INTERLUDE ======================== -->
    <section class="section glitch">
      <div class="glitch-img-w">
        <img src="/assets/images/glitch_ascenseur.webp" alt="Elevator Glitch" class="img-ascenseur" />
      </div>
      <div class="glitch-text-w">
        <div class="glitch-text-sticky-w">
          <div class="div-block-5">
            <div class="text-block-6 _3">
              pradeep t<br />software developer<br />problem solver<br />01101001 01101110
            </div>
          </div>
          <div class="div-block-5">
            <div class="text-block-6 _1">
              pradeep t<br />software developer<br />problem solver<br />01101001 01101110
            </div>
          </div>
          <div class="div-block-5">
            <div class="text-block-6 _2">
              pradeep t<br />software developer<br />problem solver<br />01101001 01101110
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ======================== FAQS SECTION ======================== -->
    <section id="faqs" class="section black">
      <div class="container">
        
        <div class="div-block-12">
          <div line="" class="faq-title-section">F</div>
          <div line="" class="faq-title-section">A</div>
          <div line="" class="faq-title-section">Q</div>
          <div line="" class="faq-title-section">S</div>
        </div>

        <div class="faq3_component">
          <div class="faq3_content-left">
            <div class="margin-bottom margin-small">
              <div line="" class="p-m">( Questions I am frequently asked )</div>
            </div>
            <a href="https://www.linkedin.com/in/pradeep-t-7aa684338/" target="_blank" rel="noopener noreferrer" class="link-2 faq-ask">
              Have another question? Let's chat ↗
            </a>
          </div>

          <div class="faq3_content">
            <div role="list" class="faq3_list">

              <!-- FAQ Item 1 -->
              <div class="faq3_accordion">
                <div class="faq3_question" tabindex="0">
                  <div class="p-xl">What is your philosophy on full-stack development?</div>
                  <div class="faq3_icon-wrapper">
                    <svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 12 12" fill="none" class="cross-faq">
                      <rect y="5" width="12" height="2" fill="currentColor"></rect>
                      <rect x="7" width="12" height="2" transform="rotate(90 7 0)" fill="currentColor"></rect>
                    </svg>
                  </div>
                </div>
                <div class="faq-separator-w"><div class="faq-separator"></div></div>
                <div class="faq3_answer">
                  <p>I believe code should serve a tangible purpose rather than adding unnecessary complexity. Clean decomposition, robust API contracts, and deliberate data modeling lead to resilient, high-performance applications that are maintainable over time.</p>
                </div>
              </div>

              <!-- FAQ Item 2 -->
              <div class="faq3_accordion">
                <div class="faq3_question" tabindex="0">
                  <div class="p-xl">What is the architecture behind SubSaver?</div>
                  <div class="faq3_icon-wrapper">
                    <svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 12 12" fill="none" class="cross-faq">
                      <rect y="5" width="12" height="2" fill="currentColor"></rect>
                      <rect x="7" width="12" height="2" transform="rotate(90 7 0)" fill="currentColor"></rect>
                    </svg>
                  </div>
                </div>
                <div class="faq-separator-w"><div class="faq-separator"></div></div>
                <div class="faq3_answer">
                  <p>SubSaver was engineered with an offline-first, zero-knowledge privacy model. All subscription records, reminder calculations, and spending analytics execute purely in client memory and localStorage. No tracking scripts or bank scrapers are used, and users retain complete ownership via standard RFC 5545 calendar and CSV exports.</p>
                </div>
              </div>

              <!-- FAQ Item 3 -->
              <div class="faq3_accordion">
                <div class="faq3_question" tabindex="0">
                  <div class="p-xl">How do you approach Data Structures and Competitive Programming?</div>
                  <div class="faq3_icon-wrapper">
                    <svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 12 12" fill="none" class="cross-faq">
                      <rect y="5" width="12" height="2" fill="currentColor"></rect>
                      <rect x="7" width="12" height="2" transform="rotate(90 7 0)" fill="currentColor"></rect>
                    </svg>
                  </div>
                </div>
                <div class="faq-separator-w"><div class="faq-separator"></div></div>
                <div class="faq3_answer">
                  <p>Having solved 400+ LeetCode problems across binary search, graphs, dynamic programming, trees, and system design, I focus on identifying underlying structural patterns, analyzing time and space trade-offs, and optimizing memory access rather than memorizing solutions.</p>
                </div>
              </div>

              <!-- FAQ Item 4 -->
              <div class="faq3_accordion">
                <div class="faq3_question" tabindex="0">
                  <div class="p-xl">How do you integrate AI and Machine Learning into production apps?</div>
                  <div class="faq3_icon-wrapper">
                    <svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 12 12" fill="none" class="cross-faq">
                      <rect y="5" width="12" height="2" fill="currentColor"></rect>
                      <rect x="7" width="12" height="2" transform="rotate(90 7 0)" fill="currentColor"></rect>
                    </svg>
                  </div>
                </div>
                <div class="faq-separator-w"><div class="faq-separator"></div></div>
                <div class="faq3_answer">
                  <p>In projects like AgriNova (deep learning CNNs for crop disease diagnosis) and the Smart India Scheme Recommendation Engine (vector semantic search with Qdrant), I combine modern machine learning models with reliable backend microservices and intuitive user interfaces.</p>
                </div>
              </div>

              <!-- FAQ Item 5 -->
              <div class="faq3_accordion">
                <div class="faq3_question" tabindex="0">
                  <div class="p-xl">What opportunities and roles are you currently looking for?</div>
                  <div class="faq3_icon-wrapper">
                    <svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 12 12" fill="none" class="cross-faq">
                      <rect y="5" width="12" height="2" fill="currentColor"></rect>
                      <rect x="7" width="12" height="2" transform="rotate(90 7 0)" fill="currentColor"></rect>
                    </svg>
                  </div>
                </div>
                <div class="faq-separator-w"><div class="faq-separator"></div></div>
                <div class="faq3_answer">
                  <p>I am actively looking for software engineering internships, open-source collaborations, and developer roles where I can contribute to challenging systems, learn from experienced engineering teams, and build impactful software.</p>
                </div>
              </div>

            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- ======================== FOOTER ======================== -->
    <footer id="footer" class="section-footer">
      <div class="container footer-c">
        <div>
          <h2 line="" class="h1-home">Let’s build <br />something great.</h2>
          <div class="space-24"></div>
          
          <div class="div-block-7">
            <div opacity="" class="div-block-6 mob">
              <a href="https://www.linkedin.com/in/pradeep-t-7aa684338/" target="_blank" rel="noopener noreferrer" class="btn w-inline-block">
                <div class="btn__text"><p class="btn__text-p">connect on linkedin</p></div>
                <div class="arrow-w"><div class="arrow"><div class="line-arrow"></div><div class="shape-arrow"></div></div></div>
              </a>
              <a href="mailto:pradeeptheivamani@gmail.com" class="btn email w-inline-block">
                <div class="btn__text"><p class="btn__text-p">drop me an email</p></div>
                <div class="arobase">@</div>
              </a>
              <a href="https://github.com/Pradeeptheivamani" target="_blank" rel="noopener noreferrer" class="btn w-inline-block">
                <div class="btn__text"><p class="btn__text-p">view github profile</p></div>
                <div class="arrow-w"><div class="arrow"><div class="line-arrow"></div><div class="shape-arrow"></div></div></div>
              </a>
            </div>

            <div class="social-links-w">
              <a href="https://github.com/Pradeeptheivamani" target="_blank" rel="noopener noreferrer" class="link footer w-inline-block">
                <div class="pointer-none">GitHub</div>
              </a>
              <a href="https://www.linkedin.com/in/pradeep-t-7aa684338/" target="_blank" rel="noopener noreferrer" class="link footer w-inline-block">
                <div class="pointer-none">LinkedIn</div>
              </a>
              <a href="https://leetcode.com/u/Pradeep182838" target="_blank" rel="noopener noreferrer" class="link footer w-inline-block">
                <div class="pointer-none">LeetCode</div>
              </a>
            </div>
          </div>

          <div class="space-150 mob-100"></div>

          <!-- Giant Footer SVG Logo -->
          <div class="footer-svg-w">
            {footer_svg}
          </div>

          <div class="space-12"></div>
        </div>

        <div class="footer-info-w">
          <div class="div-block-17">
            <h2 class="footer-info">©2026 — Pradeep T — Student Software Developer — Papanasam, Tamil Nadu, India</h2>
            <h2 class="footer-info hide-tablet">Faithfully recreated from <a href="https://noth.in/" target="_blank" rel="noopener noreferrer" style="color:#fff; text-decoration:underline;">noth.in</a></h2>
            <h2 class="footer-info hide-tablet">Built with Vite, GSAP, ScrollTrigger &amp; Lenis</h2>
          </div>

          <div class="lang-footer">
            <div class="lang-wrapper">
              <span style="font-family: 'IBM Plex Mono', monospace; font-size: 0.75rem; letter-spacing: 0.1em; color: #fff; opacity: 0.7;">
                ALL SYSTEMS OPERATIONAL
              </span>
            </div>
          </div>

          <div class="footer-link-new">
            <a href="#works" class="link-footer"><strong>WORKS</strong></a>
            <a href="#studio" class="link-footer"><strong>ABOUT</strong></a>
            <a href="#skills" class="link-footer"><strong>SKILLS</strong></a>
            <a href="#faqs" class="link-footer"><strong>FAQS</strong></a>
          </div>
        </div>

      </div>
    </footer>

  </main>

  <script type="module" src="/src/main.js"></script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Generated index.html successfully, length:", len(html_content))
