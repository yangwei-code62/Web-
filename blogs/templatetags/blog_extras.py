import re

from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

register = template.Library()

IMAGE_BLOCK_RE = re.compile(r"^!\[(?P<alt>[^\]]*)\]\((?P<src>[^)\s]+)\)$")
IMAGE_LINE_RE = re.compile(r"^[ \t]*!\[[^\]]*\]\([^)]+\)[ \t]*$", re.MULTILINE)


@register.filter
def rich_text(value):
    """Turn plain text + ![caption](/path.png) blocks into safe HTML."""
    text = (value or "").replace("\r\n", "\n").strip()
    if not text:
        return ""

    parts = []
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block:
            continue
        match = IMAGE_BLOCK_RE.match(block)
        if match:
            alt = escape(match.group("alt"))
            src = escape(match.group("src"))
            caption = f"<figcaption>{alt}</figcaption>" if alt else ""
            parts.append(
                f'<figure class="post-figure">'
                f'<img src="{src}" alt="{alt}" loading="lazy">{caption}</figure>'
            )
        else:
            paragraph = "<br>".join(escape(line) for line in block.split("\n"))
            parts.append(f"<p>{paragraph}</p>")

    return mark_safe("\n".join(parts))


@register.filter
def plain_text(value):
    """Remove image blocks for the homepage excerpt."""
    return IMAGE_LINE_RE.sub("", value or "").strip()
