import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

with open(ROOT / "design-tokens.json", encoding="utf-8") as file:
    tokens = json.load(file)

colors = tokens["colors"]
dark = tokens["themes"]["dark"]
light = tokens["themes"]["light"]
fonts = tokens["typography"]
radius = tokens["radius"]
spacing = tokens["spacing"]


def theme_variables(theme):
    return f"""
    --bg: {theme["background"]};
    --panel: {theme["panel"]};
    --card: {theme["card"]};
    --text: {theme["text"]};
    --muted: {theme["muted"]};
    --line: {theme["border"]};
"""


css = f"""/* Generated from design-tokens.json.
   Do not edit manually. */

:root {{
    {theme_variables(dark)}

    --primary: {colors["primary"]};
    --cyan: var(--primary);
    --blue: var(--primary);
    --secondary: {colors["secondary"]};

    --green: {colors["success"]};
    --orange: {colors["warning"]};
    --danger: {colors["danger"]};
    --purple: {colors["purple"]};

    --font-main: '{fonts["primary"]}', sans-serif;
    --font-mono: '{fonts["monospace"]}', monospace;

    --radius-sm: {radius["small"]}px;
    --radius-md: {radius["medium"]}px;
    --radius-lg: {radius["large"]}px;

    --space-xs: {spacing["xs"]}px;
    --space-sm: {spacing["sm"]}px;
    --space-md: {spacing["md"]}px;
    --space-lg: {spacing["lg"]}px;
    --space-xl: {spacing["xl"]}px;
}}

[data-theme="light"] {{
    {theme_variables(light)}
}}
"""

output = ROOT / "assets" / "css" / "tokens.css"

output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(css, encoding="utf-8")

print("Running Coder design tokens generated successfully.")