"""Keep optional resources off pages that don't use them."""

import re
from urllib.parse import unquote, urlsplit

import imagesize
from mkdocs.plugins import event_priority


def on_config(config, **kwargs):
    # The changelog plugin adds this globally. main.html loads it on demand.
    if "css/timeline.css" in config.extra_css:
        config.extra_css.remove("css/timeline.css")


_IMAGE = re.compile(
    r"<!--.*?-->|<script\b.*?</script\s*>|<style\b.*?</style\s*>|"
    r"""(?P<img><img\s+(?:[^>"']|"[^"]*"|'[^']*')*>)""",
    re.IGNORECASE | re.DOTALL,
)


def _dimensions(tag, files):
    """Reserve space before local images load, including percentage-width images."""
    src = re.search(r"""\ssrc=["'](/assets/images/[^"']+)["']""", tag)
    if not src or re.search(r"\s(?:height|style|srcset)\s*=", tag, re.I):
        return ""
    file = files.get_file_from_path(unquote(urlsplit(src[1]).path[1:]))
    if not file or not file.abs_src_path:
        return ""
    try:
        width, height = imagesize.get(file.abs_src_path)
    except (OSError, ValueError):
        return ""
    if width <= 0 or height <= 0:
        return ""
    if re.search(r"\swidth\s*=", tag, re.I):
        return f' style="aspect-ratio: auto {width} / {height}"'
    return f' width="{width}" height="{height}"'


@event_priority(-50)
def on_page_content(html, page, files, **kwargs):
    # GLightbox has already wrapped eligible images at this point.
    if "glightbox" not in html:
        page.meta["glightbox"] = False

    if "<img" not in html.lower():
        return html

    first_image = True

    def optimize_image(match):
        nonlocal first_image
        tag = match["img"]
        if not tag or re.search(r"\b(?:twemoji|emojione|gemoji)\b", tag):
            return match[0]
        attrs = _dimensions(tag, files)
        if not first_image and not re.search(r"\sloading\s*=", tag, re.I):
            attrs += ' loading="lazy"'
        first_image = False
        return tag[:4] + attrs + tag[4:]

    return _IMAGE.sub(optimize_image, html)
