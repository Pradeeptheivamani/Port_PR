import re
import os

with open('nothin_style_0.css', 'r', encoding='utf-8') as f:
    css0 = f.read()

with open('nothin_style_1.css', 'r', encoding='utf-8') as f:
    css1 = f.read()

combined = css0 + "\n\n" + css1

# Replace Webflow CDN font URLs with local font URLs
font_map = {
    '6a0c501c42b9751b78a9d1ce_PPNeueMontreal-Thin.woff2': '/assets/fonts/PPNeueMontreal-Thin.woff2',
    '6a0c501c42b9751b78a9d1d6_PPNeueMontreal-Light.woff2': '/assets/fonts/PPNeueMontreal-Light.woff2',
    '6a0c501c42b9751b78a9d1cf_PPNeueMontreal-Book.woff2': '/assets/fonts/PPNeueMontreal-Book.woff2',
    '6a0c501c42b9751b78a9d1cd_PPNeueMontreal-Regular.woff2': '/assets/fonts/PPNeueMontreal-Regular.woff2',
    '6a0c501c42b9751b78a9d1cc_PPNeueMontreal-Medium.woff2': '/assets/fonts/PPNeueMontreal-Medium.woff2',
    '6a0c501c42b9751b78a9d1d2_PPNeueMontreal-SemiBold.woff2': '/assets/fonts/PPNeueMontreal-SemiBold.woff2',
    '6a0c501c42b9751b78a9d1d4_PPNeueMontreal-Bold.woff2': '/assets/fonts/PPNeueMontreal-Bold.woff2'
}

for cdn_name, local_path in font_map.items():
    combined = re.sub(rf'https://cdn\.prod\.website-files\.com/[^/]+/{cdn_name}', local_path, combined)

# Add custom helper styles for smooth cursor, modal, and animations
custom_helpers = """
/* Custom Enhancements for Pradeep T Portfolio */
:root {
  --black: #000000;
  --white: #ffffff;
  --gray: #888888;
  --border-light: rgba(255, 255, 255, 0.2);
  --border-dark: rgba(0, 0, 0, 0.15);
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

html {
  font-size: calc(0rem + 1vw);
  background-color: var(--white);
  color: var(--black);
  scroll-behavior: auto;
}

@media screen and (min-width: 992px) {
  html { font-size: calc(0rem + 1vw); }
}

@media screen and (max-width: 991px) {
  html { font-size: 16px; }
}

body {
  font-family: Ppneuemontreal, "PP Neue Montreal", Arial, sans-serif;
  overflow-x: hidden;
  background-color: var(--white);
  color: var(--black);
}

body ::-webkit-scrollbar,
body::-webkit-scrollbar {
  display: none;
}
body {
  -ms-overflow-style: none;
  scrollbar-width: none;
}

/* Custom interactive project links & badges */
.work_item {
  position: relative;
  transition: opacity 0.3s ease;
}
.work_item:hover {
  opacity: 1;
}

.featured-badge {
  display: inline-block;
  font-family: "IBM Plex Mono", monospace;
  font-size: 0.65rem;
  letter-spacing: 0.1em;
  padding: 0.2rem 0.6rem;
  border-radius: 2rem;
  background: #ffffff;
  color: #000000;
  font-weight: 600;
  text-transform: uppercase;
  margin-left: 0.8rem;
  vertical-align: middle;
}

.project-tech-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 0.5rem;
}

.tech-tag {
  font-family: "IBM Plex Mono", monospace;
  font-size: 0.75rem;
  letter-spacing: 0.05em;
  opacity: 0.65;
  text-transform: uppercase;
}

.project-links {
  display: flex;
  gap: 1rem;
  margin-top: 0.8rem;
}

.project-btn {
  font-family: Ppneuemontreal, sans-serif;
  font-size: 0.8rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  padding: 0.4rem 1rem;
  border: 1px solid rgba(255, 255, 255, 0.4);
  border-radius: 2rem;
  color: #ffffff;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  transition: all 0.3s ease;
}

.project-btn:hover {
  border-color: #ffffff;
  background: rgba(255, 255, 255, 0.15);
}

/* Modal for Ask Me Anything / Contact */
.contact-modal {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.85);
  backdrop-filter: blur(8px);
  z-index: 2000;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 2rem;
}

.contact-modal.active {
  display: flex;
}

.modal-content {
  background: #111111;
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 1.5rem;
  max-width: 600px;
  width: 100%;
  padding: 2.5rem;
  color: #ffffff;
  position: relative;
}

.modal-close {
  position: absolute;
  top: 1.5rem;
  right: 1.5rem;
  background: none;
  border: none;
  color: #ffffff;
  font-size: 1.5rem;
  cursor: pointer;
}
"""

os.makedirs('src/styles', exist_ok=True)
with open('src/styles/main.css', 'w', encoding='utf-8') as out:
    out.write(combined + "\n\n" + custom_helpers)

print("Created src/styles/main.css, size:", os.path.getsize('src/styles/main.css'))
