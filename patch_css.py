import os

ROOT = r"c:\Users\LENOVO\Desktop\erupify"
STYLE_CSS = os.path.join(ROOT, "style.css")
DASH_CSS = os.path.join(ROOT, "dashboard", "dashboard.css")

with open(STYLE_CSS, 'r', encoding='utf-8') as f:
    style_content = f.read()

start_idx = style_content.find("/* Tools Section */")
end_idx = style_content.find("/* RTL support helper classes */")
modal_start = style_content.find("/* Modal Styles */")

tools_css = ""
if start_idx != -1 and end_idx != -1:
    tools_css += style_content[start_idx:end_idx]
    # Remove from style.css
    style_content = style_content[:start_idx] + style_content[end_idx:]
elif modal_start != -1 and end_idx != -1:
    # If tools section was already removed by accident, try just modals
    tools_css += style_content[modal_start:end_idx]
    style_content = style_content[:modal_start] + style_content[end_idx:]

if tools_css:
    with open(STYLE_CSS, 'w', encoding='utf-8') as f:
        f.write(style_content)
    with open(DASH_CSS, 'a', encoding='utf-8') as f:
        f.write("\n\n/* --- MIGRATED TOOLS & MODALS CSS --- */\n" + tools_css)
    print("CSS extracted successfully.")
else:
    print("Could not find CSS range.")
