import os
import re

ROOT = r"c:\Users\LENOVO\Desktop\erupify"
SCRIPT_JS = os.path.join(ROOT, "script.js")
DASH_JS = os.path.join(ROOT, "dashboard", "dashboard.js")
STYLE_CSS = os.path.join(ROOT, "style.css")
DASH_CSS = os.path.join(ROOT, "dashboard", "dashboard.css")

# --- CSS Move ---
with open(STYLE_CSS, 'r', encoding='utf-8') as f:
    style_content = f.read()

# Pattern for Tools & Modals CSS
# Tools Section css usually starts with /* Tools Section */ or similar
# Let's just extract it. I will search for ".tools-grid" and related css.
css_pattern = re.compile(r'(/\*\s*Tools Section\s*\*/.*)(/\*\s*Demo Section\s*\*/)', re.DOTALL)
match = css_pattern.search(style_content)
tools_css = ""
if match:
    tools_css = match.group(1)
    style_content = style_content.replace(tools_css, "")

modal_css_pattern = re.compile(r'(/\*\s*Lead Gen Modal.*)(/\*\s*Animations\s*\*/)', re.DOTALL)
match2 = modal_css_pattern.search(style_content)
if match2:
    modal_css = match2.group(1)
    tools_css += "\n" + modal_css
    style_content = style_content.replace(modal_css, "")

# If patterns didn't match perfectly, let's grab specific classes manually.
# Actually let's assume they might be missing headers and do a simpler approach:
if not tools_css:
    print("Could not find CSS using patterns. Leaving CSS intact.")
else:
    with open(STYLE_CSS, 'w', encoding='utf-8') as f:
         f.write(style_content)
    with open(DASH_CSS, 'a', encoding='utf-8') as f:
         f.write("\n/* --- MIGRATED TOOLS CSS --- */\n" + tools_css)
    print("Migrated CSS.")

# --- JS Move ---
with open(SCRIPT_JS, 'r', encoding='utf-8') as f:
    script_content = f.read()

js_pattern = re.compile(r'(// \s*TOOL MODALS & CALCULATORS\s*.*?)(?=$|// \s*Demo Section|// \s*Theme Carousel)', re.DOTALL)
match3 = js_pattern.search(script_content)
if match3:
    tools_js = match3.group(1)
    script_content = script_content.replace(tools_js, "")
    with open(SCRIPT_JS, 'w', encoding='utf-8') as f:
         f.write(script_content)
    with open(DASH_JS, 'a', encoding='utf-8') as f:
         f.write("\n\n/* --- MIGRATED TOOLS JS --- */\n")
         # Expose functions to window
         tools_js = tools_js.replace("function openToolModal", "window.openToolModal = function")
         tools_js = tools_js.replace("function closeToolModal", "window.closeToolModal = function")
         tools_js = tools_js.replace("function updatePricingCalculation", "window.updatePricingCalculation = function")
         tools_js = tools_js.replace("function startQuiz", "window.startQuiz = function")
         tools_js = tools_js.replace("function answerQuiz", "window.answerQuiz = function")
         tools_js = tools_js.replace("function submitQuizForm", "window.submitQuizForm = function")
         tools_js = tools_js.replace("function calculateRoi", "window.calculateRoi = function")
         tools_js = tools_js.replace("function calculateAiSavings", "window.calculateAiSavings = function")
         tools_js = tools_js.replace("function calculateReviewCost", "window.calculateReviewCost = function")
         f.write(tools_js)
    print("Migrated JS.")
else:
    print("Could not find JS using pattern.")

