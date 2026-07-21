import os
import re

# Paths
ROOT = r"c:\Users\LENOVO\Desktop\erupify"
INDEX_HTML = os.path.join(ROOT, "index.html")
DASH_INDEX = os.path.join(ROOT, "dashboard", "index.html")
SCRIPT_JS = os.path.join(ROOT, "script.js")
DASH_JS = os.path.join(ROOT, "dashboard", "dashboard.js")
STYLE_CSS = os.path.join(ROOT, "style.css")
DASH_CSS = os.path.join(ROOT, "dashboard", "dashboard.css")

with open(INDEX_HTML, 'r', encoding='utf-8') as f:
    index_content = f.read()

# 1. Remove nav link for Tools
nav_pattern = re.compile(r'<a href="#tools"[^>]*>.*?</a>', re.DOTALL)
index_content = nav_pattern.sub('', index_content)

# 2. Extract Tools Section
tools_section_pattern = re.compile(r'(<!-- Tools Section -->\s*<section id="tools".*?</section>)', re.DOTALL)
tools_match = tools_section_pattern.search(index_content)
tools_html = tools_match.group(1) if tools_match else ""
index_content = tools_section_pattern.sub('', index_content)

# Modify extracted Tools section for Dashboard
tools_html = tools_html.replace('id="tools"', 'id="section-tools"')
tools_html = tools_html.replace('class="section container"', 'class="page-section"')

# 3. Extract Modals
modals_pattern = re.compile(r'(<!-- Pricing Calculator Modal -->.*<!-- Review Cost Calculator Modal -->.*?</div>\s*</div>\s*</div>)', re.DOTALL)
modals_match = modals_pattern.search(index_content)
modals_html = modals_match.group(1) if modals_match else ""
index_content = modals_pattern.sub('', index_content)

# Save index.html
with open(INDEX_HTML, 'w', encoding='utf-8') as f:
    f.write(index_content)

print("Updated index.html")

# 4. Update dashboard/index.html
with open(DASH_INDEX, 'r', encoding='utf-8') as f:
    dash_content = f.read()

# Insert Tools section before </main>
if '<section class="page-section" id="section-tools">' not in dash_content:
    dash_content = dash_content.replace('</main>', f'\n    {tools_html}\n  </main>')

# Insert Modals before <script type="module" src="dashboard.js"></script>
if '<!-- Pricing Calculator Modal -->' not in dash_content:
    dash_content = dash_content.replace('<script type="module" src="dashboard.js"></script>', f'\n{modals_html}\n\n<script type="module" src="dashboard.js"></script>')

with open(DASH_INDEX, 'w', encoding='utf-8') as f:
    f.write(dash_content)

print("Updated dashboard/index.html")
