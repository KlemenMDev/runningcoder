"""
Running Coder PDF Design System.

Automatically generated from design-tokens.json.
"""

BRAND = {'initials': 'RC',
 'name': 'Running Coder',
 'slogan': 'Optimizing the Human Engine',
 'tagline': 'Run. Code. Measure. Repeat.',
 'version': '1.0.0',
 'website': 'https://runningcoder.dev'}

COLORS = {'danger': '#EF4444',
 'primary': '#22D3EE',
 'purple': '#A855F7',
 'secondary': '#29B6F6',
 'success': '#22C55E',
 'warning': '#F97316',
 'white': '#FFFFFF',
 'yellow': '#EAB308'}

THEMES = {'dark': {'background': '#06101E',
          'border': '#1B2B3F',
          'card': '#182235',
          'muted': '#94A3B8',
          'panel': '#121826',
          'text': '#F8FAFC'},
 'light': {'background': '#F8FAFC',
           'border': '#E2E8F0',
           'card': '#FFFFFF',
           'muted': '#64748B',
           'panel': '#F1F5F9',
           'text': '#06101E'}}

THEME_ROLES = {'dark': {'accent_text': '#22D3EE',
          'danger_text': '#F87171',
          'primary_button_text': '#06101E',
          'success_text': '#4ADE80',
          'warning_text': '#FB923C'},
 'light': {'accent_text': '#087B91',
           'danger_text': '#B91C1C',
           'primary_button_text': '#06101E',
           'success_text': '#166534',
           'warning_text': '#C2410C'}}

SPORT_COLORS = {'basketball': '#F97316',
 'breathing': '#38BDF8',
 'core': '#EAB308',
 'cycling': '#A855F7',
 'indoor_cycling': '#A855F7',
 'mobility': '#22C55E',
 'other': '#64748B',
 'recovery': '#94A3B8',
 'running': '#22D3EE',
 'strength': '#EAB308',
 'trail_running': '#14B8A6',
 'walking': '#84CC16'}

TRAINING_COLORS = {'easy': '#22C55E',
 'endurance': '#22D3EE',
 'half_marathon_pace': '#A855F7',
 'intervals': '#EF4444',
 'marathon_pace': '#29B6F6',
 'recovery': '#94A3B8',
 'rest': '#64748B',
 'strides': '#EAB308',
 'threshold': '#F97316'}

METRIC_COLORS = {'cadence': '#EAB308',
 'elevation': '#22C55E',
 'fatigue': '#F97316',
 'fitness': '#38BDF8',
 'heart_rate': '#EF4444',
 'pace': '#22D3EE',
 'power': '#A855F7',
 'recovery': '#22C55E',
 'speed': '#29B6F6',
 'training_load': '#A855F7'}

LEVEL_COLORS = {'advanced': '#F97316',
 'beginner': '#22C55E',
 'expert': '#A855F7',
 'intermediate': '#22D3EE'}

TYPOGRAPHY = {'monospace': 'JetBrains Mono', 'primary': 'Inter'}

PDF_CONFIG = {'default_language': 'en', 'margin_mm': 15, 'size': 'A4'}

RADIUS = {'large': 16, 'medium': 12, 'small': 8}

SPACING = {'lg': 24, 'md': 16, 'sm': 8, 'xl': 32, 'xs': 4}


def get_pdf_theme(mode="dark"):

    if mode not in THEMES:
        raise ValueError(f"Unknown PDF theme: {mode}")

    return {

        "brand": BRAND,

        "theme": {
            **THEMES[mode],
            **THEME_ROLES[mode]
        },

        "colors": COLORS,
        "training": TRAINING_COLORS,
        "sports": SPORT_COLORS,
        "metrics": METRIC_COLORS,
        "levels": LEVEL_COLORS,
        "typography": TYPOGRAPHY,
        "config": PDF_CONFIG

    }
