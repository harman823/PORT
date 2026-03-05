import re

file_path = "c:/Users/harma/OneDrive/Desktop/PORTFOLIO/AW-2025-Portfolio/src/components/SAbout.astro"
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove awards from frontmatter
content = re.sub(r'// Awards are nice.*?const awards = \{.*?\n\}\n', '', content, flags=re.DOTALL)

# Remove the awards block
content = re.sub(r'<div class="s__block s__block--awards">.*?</div><!-- \.s__block -->', '', content, flags=re.DOTALL)

# Remove grid and canvas
content = re.sub(r'<svg class="s__grid js-grid">.*?</svg>\n\n\s*<canvas class="s__canvas js-canvas"></canvas>', '', content, flags=re.DOTALL)

# Remove script
content = re.sub(r'<script>.*?</script>', '', content, flags=re.DOTALL)

# Remove --offset-y from .s__inner
content = re.sub(r'transform: translate3d\(0, var\(--offset-y\), 0\);\n\n\s*will-change: transform;', '', content, flags=re.DOTALL)

# Remove .s__awards css
content = re.sub(r'\.s__awards \{.*?(?=\n\s*\.s__grid|\n\s*&\.is-out-of-view)', '', content, flags=re.DOTALL)

# Remove .s__grid and canvas css
content = re.sub(r'\.s__grid \{.*?(?=\n\s*\.s__canvas|\n\s*&\.is-out-of-view)', '', content, flags=re.DOTALL)
content = re.sub(r'\.s__canvas \{.*?(?=\n\s*&\.is-out-of-view)', '', content, flags=re.DOTALL)

# Remove out-of-view css for grid and canvas
# Note: we should just remove these inside .is-out-of-view
content = re.sub(r'\s*\.s__grid,\s*\.s__canvas \{\s*display: none;\s*\}', '', content, flags=re.DOTALL)
content = re.sub(r'\s*\.s__inner \{\s*transform: none;\s*will-change: none;\s*\}', '', content, flags=re.DOTALL)
content = re.sub(r'&\.is-out-of-view \{\s*\}', '', content, flags=re.DOTALL)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("done")
