
import json

from pathlib import Path
from pprint import pformat


ROOT = Path(__file__).resolve().parent.parent

with open(ROOT / "design-tokens.json", encoding="utf-8") as file:
    tokens = json.load(file)


colors = tokens["colors"]
dark = tokens["themes"]["dark"]
light = tokens["themes"]["light"]

fonts = tokens["typography"]
radius = tokens["radius"]
spacing = tokens["spacing"]

sports = tokens["sports"]
training = tokens["training"]
metrics = tokens["metrics"]
levels = tokens["levels"]

theme_roles = tokens["theme_roles"]


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def write_file(path, content):

    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(
        content,
        encoding="utf-8"
    )

    print(f"Generated: {path.relative_to(ROOT)}")


def css_variables(prefix, values):

    return "\n".join(
        f"    --{prefix}-{key.replace('_', '-')}: {value};"
        for key, value in values.items()
    )


def theme_variables(theme, roles):

    return f"""
    --bg: {theme["background"]};
    --panel: {theme["panel"]};
    --card: {theme["card"]};
    --text: {theme["text"]};
    --muted: {theme["muted"]};
    --line: {theme["border"]};

    --accent-text: {roles["accent_text"]};
    --primary-button-text: {roles["primary_button_text"]};
    --success-text: {roles["success_text"]};
    --warning-text: {roles["warning_text"]};
    --danger-text: {roles["danger_text"]};
"""


# ==========================================
# 1. WEB DESIGN SYSTEM
# ==========================================

css = f"""/* Generated from design-tokens.json.
   Do not edit manually. */

:root {{

    /* Theme */

    {theme_variables(dark, theme_roles["dark"])}

    /* Brand colors */

    --primary: {colors["primary"]};
    --cyan: var(--primary);
    --blue: var(--primary);
    --secondary: {colors["secondary"]};

    --green: {colors["success"]};
    --orange: {colors["warning"]};
    --danger: {colors["danger"]};
    --purple: {colors["purple"]};
    --yellow: {colors["yellow"]};

    /* Typography */

    --font-main: '{fonts["primary"]}', sans-serif;
    --font-mono: '{fonts["monospace"]}', monospace;

    /* Radius */

    --radius-sm: {radius["small"]}px;
    --radius-md: {radius["medium"]}px;
    --radius-lg: {radius["large"]}px;

    /* Spacing */

    --space-xs: {spacing["xs"]}px;
    --space-sm: {spacing["sm"]}px;
    --space-md: {spacing["md"]}px;
    --space-lg: {spacing["lg"]}px;
    --space-xl: {spacing["xl"]}px;

    /* Sport colors */

{css_variables("sport", sports)}

    /* Training colors */

{css_variables("training", training)}

    /* Performance metrics */

{css_variables("metric", metrics)}

    /* Training levels */

{css_variables("level", levels)}

}}

[data-theme="light"] {{

    {theme_variables(light, theme_roles["light"])}

}}
"""


write_file(
    ROOT / "assets" / "css" / "tokens.css",
    css
)


# ==========================================
# 2. PYTHON / FLET DESIGN SYSTEM
# ==========================================

python_theme = f'''"""
Running Coder Design System.

Automatically generated from design-tokens.json.
Do not edit manually.
"""

BRAND = {pformat(tokens["brand"])}

COLORS = {pformat(colors)}

THEMES = {pformat(tokens["themes"])}

THEME_ROLES = {pformat(theme_roles)}

SPORT_COLORS = {pformat(sports)}

TRAINING_COLORS = {pformat(training)}

METRIC_COLORS = {pformat(metrics)}

LEVEL_COLORS = {pformat(levels)}

TYPOGRAPHY = {pformat(fonts)}

FONT_SIZES = {pformat(tokens["font_sizes"])}

FONT_WEIGHTS = {pformat(tokens["font_weights"])}

RADIUS = {pformat(radius)}

SPACING = {pformat(spacing)}

COMPONENTS = {pformat(tokens["components"])}


def get_theme(mode="dark"):

    if mode not in THEMES:
        raise ValueError(f"Unknown theme: {{mode}}")

    return {{
        **THEMES[mode],
        **THEME_ROLES[mode]
    }}


def get_sport_color(sport):

    return SPORT_COLORS.get(
        sport,
        SPORT_COLORS["other"]
    )


def get_training_color(training_type):

    return TRAINING_COLORS.get(
        training_type,
        TRAINING_COLORS["easy"]
    )


def get_metric_color(metric):

    return METRIC_COLORS.get(
        metric,
        COLORS["primary"]
    )
'''


write_file(
    ROOT / "design" / "generated" / "theme.py",
    python_theme
)


# ==========================================
# 3. PDF DESIGN SYSTEM
# ==========================================

pdf_theme = f'''"""
Running Coder PDF Design System.

Automatically generated from design-tokens.json.
"""

BRAND = {pformat(tokens["brand"])}

COLORS = {pformat(colors)}

THEMES = {pformat(tokens["themes"])}

THEME_ROLES = {pformat(theme_roles)}

SPORT_COLORS = {pformat(sports)}

TRAINING_COLORS = {pformat(training)}

METRIC_COLORS = {pformat(metrics)}

LEVEL_COLORS = {pformat(levels)}

TYPOGRAPHY = {pformat(fonts)}

PDF_CONFIG = {pformat(tokens["formats"]["pdf"])}

RADIUS = {pformat(radius)}

SPACING = {pformat(spacing)}


def get_pdf_theme(mode="dark"):

    if mode not in THEMES:
        raise ValueError(f"Unknown PDF theme: {{mode}}")

    return {{

        "brand": BRAND,

        "theme": {{
            **THEMES[mode],
            **THEME_ROLES[mode]
        }},

        "colors": COLORS,
        "training": TRAINING_COLORS,
        "sports": SPORT_COLORS,
        "metrics": METRIC_COLORS,
        "levels": LEVEL_COLORS,
        "typography": TYPOGRAPHY,
        "config": PDF_CONFIG

    }}
'''


write_file(
    ROOT / "design" / "generated" / "pdf_theme.py",
    pdf_theme
)


# ==========================================
# 4. SOCIAL MEDIA DESIGN SYSTEM
# ==========================================

social_theme = {

    "brand": tokens["brand"],

    "colors": colors,

    "themes": tokens["themes"],

    "theme_roles": theme_roles,

    "sports": sports,

    "training": training,

    "metrics": metrics,

    "levels": levels,

    "typography": fonts,

    "font_sizes": tokens["font_sizes"],

    "font_weights": tokens["font_weights"],

    "radius": radius,

    "spacing": spacing,

    "formats": tokens["formats"]

}


write_file(

    ROOT / "design" / "generated" / "social_theme.json",

    json.dumps(
        social_theme,
        indent=4,
        ensure_ascii=False
    ) + "\n"

)


# ==========================================
# DONE
# ==========================================

print()
print("========================================")
print("RUNNING CODER DESIGN SYSTEM")
print("All design tokens generated successfully.")
print("========================================")
