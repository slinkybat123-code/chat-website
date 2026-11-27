"""Small building blocks shared by the pages."""
from html import escape as esc

# Simple line icons drawn for this site (24 × 24, round caps). Decorative: screen readers skip them.
ICONS = {
    "phone": '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 18.5h3"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
    "noad": '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "flame": '<path d="M12 22c4 0 7-2.7 7-6.6 0-3.1-1.8-5-3.4-6.8-.3 1.6-1.1 2.8-2.3 3.4.3-3.3-1.2-6.6-4.3-9-.1 3.1-1.6 5.2-3.2 7C4.6 11.3 5 13 5 15.4 5 19.3 8 22 12 22z"/>',
    "check": '<path d="M4.5 12.5l5 5 10-11"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',
    "download": '<path d="M12 3v12M7 10l5 5 5-5M4 20h16"/>',
}


def icon(name, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


def todo(what):
    """A marked blank for a fact the owner still has to give. check.py lists every one."""
    return f'<mark class="todo" data-todo>[{esc(what)}]</mark>'


def fact(value, what):
    """The value if it is set, otherwise a marked blank that says what is missing."""
    return esc(value) if value else todo(what)


def eyebrow(text):
    return f'<p class="eyebrow">{esc(text)}</p>'


def mailto(address, label=None):
    return f'<a href="mailto:{esc(address)}">{esc(label or address)}</a>'
