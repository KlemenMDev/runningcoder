"""
Running Coder Design System.

Automatically generated from design-tokens.json.
Do not edit manually.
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

FONT_SIZES = {'body': 16,
 'caption': 11,
 'display': 56,
 'heading': 28,
 'small': 13,
 'subtitle': 20,
 'title': 36}

FONT_WEIGHTS = {'bold': 700, 'extra_bold': 800, 'medium': 500, 'regular': 400, 'semibold': 600}

RADIUS = {'large': 16, 'medium': 12, 'small': 8}

SPACING = {'lg': 24, 'md': 16, 'sm': 8, 'xl': 32, 'xs': 4}

COMPONENTS = {'button': {'height': 48, 'radius': 8},
 'card': {'border_width': 1, 'padding': 24, 'radius': 16},
 'icon': {'large': 32, 'medium': 24, 'small': 16},
 'input': {'height': 48, 'radius': 8}}


def get_theme(mode="dark"):

    if mode not in THEMES:
        raise ValueError(f"Unknown theme: {mode}")

    return {
        **THEMES[mode],
        **THEME_ROLES[mode]
    }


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
