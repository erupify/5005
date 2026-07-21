import os

ROOT = r"c:\Users\LENOVO\Desktop\erupify"
SCRIPT_JS = os.path.join(ROOT, "script.js")
DASH_JS = os.path.join(ROOT, "dashboard", "dashboard.js")
STYLE_CSS = os.path.join(ROOT, "style.css")
DASH_CSS = os.path.join(ROOT, "dashboard", "dashboard.css")

# --- JS Move ---
with open(SCRIPT_JS, 'r', encoding='utf-8') as f:
    script_content = f.read()

js_start = script_content.find("// ── Modal Triggers for Tools ──────────────────────────────")
js_end = script_content.find("// ── Theme Carousel ──────────────────────────────────")

if js_start != -1 and js_end != -1:
    tools_js = script_content[js_start:js_end]
    # Remove from script.js
    script_content = script_content[:js_start] + script_content[js_end:]
    with open(SCRIPT_JS, 'w', encoding='utf-8') as f:
        f.write(script_content)
    
    # Add to dashboard.js
    tools_js = tools_js.replace("window.openToolModal = function", "window.openToolModal = function")
    # Actually just expose to window if they are not already. In script.js they are `window.xxx = function`.
    with open(DASH_JS, 'a', encoding='utf-8') as f:
        f.write("\n\n/* --- MIGRATED TOOLS JS --- */\n" + tools_js)
    print("JS extracted successfully.")
else:
    print(f"JS not found. start={js_start}, end={js_end}")

# --- CSS Move ---
with open(STYLE_CSS, 'r', encoding='utf-8') as f:
    style_content = f.read()

tools_css = ""
css1_start = style_content.find("/* Tools Section */")
css1_end = style_content.find("/* Demo Section */")
if css1_start != -1 and css1_end != -1:
    tools_css += style_content[css1_start:css1_end]
    style_content = style_content[:css1_start] + style_content[css1_end:]

css2_start = style_content.find("/* Lead Gen Modal")
css2_end = style_content.find("/* Animations */")
if css2_start != -1 and css2_end != -1:
    tools_css += "\n" + style_content[css2_start:css2_end]
    style_content = style_content[:css2_start] + style_content[css2_end:]

if tools_css:
    with open(STYLE_CSS, 'w', encoding='utf-8') as f:
        f.write(style_content)
    with open(DASH_CSS, 'a', encoding='utf-8') as f:
        f.write("\n\n/* --- MIGRATED TOOLS CSS --- */\n" + tools_css)
    print("CSS extracted successfully.")
else:
    print("CSS not found.")
