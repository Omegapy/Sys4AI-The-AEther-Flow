"""Bounded HTML, stylesheet and scientific markup for offline reading copies."""
from collections import Counter
from hashlib import sha256
from html.entities import html5
from html.parser import HTMLParser
from pathlib import Path
import os
import posixpath
import re
import stat
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET


MAX_HTML = 250_000
MAX_SVG = 250_000
MAX_MATH = 24_000
MAX_STYLE = 24_000
MAX_NODES = 2_400
MAX_DEPTH = 32
ANCHOR = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,79}\Z")
PATH_COMPONENT = re.compile(r"[A-Za-z0-9_.-]+\Z")
POLICY = "default-src 'none'; style-src file:; img-src file:; base-uri 'none'; form-action 'none'"
SVG_NS = "http://www.w3.org/2000/svg"
MATH_NS = "http://www.w3.org/1998/Math/MathML"


class ProfileError(ValueError):
    """The candidate is outside the offline reading profile."""


def require(condition, message):
    if not condition:
        raise ProfileError(message)


def relative_path(path):
    require(isinstance(path, str) and 0 < len(path) <= 512, "Invalid project path")
    parts = path.split("/")
    require(len(parts) <= MAX_DEPTH and all(
        PATH_COMPONENT.fullmatch(part) and part.casefold() not in (".", "..", ".git")
        for part in parts
    ), f"Unsafe project path {path!r}")
    return path


def local_url(source, href):
    """Resolve a canonical file-tree link independently of the working directory."""
    relative_path(source)
    require(isinstance(href, str) and 0 < len(href) <= 600, "Invalid link length")
    route, has_fragment, anchor = href.partition("#")
    require(not has_fragment or ANCHOR.fullmatch(anchor), f"Invalid fragment {href!r}")
    require(route or has_fragment, "Empty navigation link")
    if not route:
        return source, anchor
    require(all(part == ".." or PATH_COMPONENT.fullmatch(part) for part in route.split("/")),
            f"Invalid relative URL {href!r}")
    origin = posixpath.dirname(source)
    target = relative_path(posixpath.normpath(posixpath.join(origin, route)))
    require(route == posixpath.relpath(target, origin or "."), f"Noncanonical URL {href!r}")
    return target, anchor if has_fragment else None


def external_url(href):
    require(len(href) <= 1_024 and all(32 < ord(c) < 127 and c != "\\" for c in href),
            "Unsafe external reference")
    try:
        parsed = urlsplit(href)
        hostname = parsed.hostname
        _ = parsed.port
    except ValueError as error:
        raise ProfileError("Invalid external reference") from error
    require(parsed.scheme in ("http", "https") and hostname and parsed.username is None
            and parsed.password is None, "Unsafe external reference")


def read_text(raw, limit, name):
    require(isinstance(raw, bytes) and 0 < len(raw) <= limit, f"{name} byte limit")
    try:
        value = raw.decode("utf-8")
    except UnicodeError as error:
        raise ProfileError(f"Invalid UTF-8 in {name}") from error
    require(all(ord(c) >= 32 or c in "\t\n\r" for c in value), f"Control character in {name}")
    return value


def pinned_bytes(root, ref, limit):
    """Read a regular, exactly named and hashed project file."""
    shown = relative_path(ref["path"])
    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    directory = os.open(root, directory_flags)
    try:
        parts = shown.split("/")
        for name in parts[:-1]:
            require(name in os.listdir(directory), f"Missing exact-case input {shown!r}")
            child = os.open(name, directory_flags, dir_fd=directory)
            os.close(directory)
            directory = child
        leaf = parts[-1]
        require(leaf in os.listdir(directory), f"Missing exact-case input {shown!r}")
        descriptor = os.open(leaf, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=directory)
        with os.fdopen(descriptor, "rb") as source:
            before = os.fstat(source.fileno())
            require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_size <= limit,
                    f"Nonregular, aliased or oversized input {shown!r}")
            raw = source.read(limit + 1)
            after = os.fstat(source.fileno())
            require((before.st_size, before.st_mtime_ns, before.st_ctime_ns) ==
                    (after.st_size, after.st_mtime_ns, after.st_ctime_ns), f"Input changed during read {shown!r}")
    except OSError as error:
        raise ProfileError(f"Unavailable regular project input {shown!r}") from error
    finally:
        os.close(directory)
    require(len(raw) <= limit and sha256(raw).hexdigest() == ref["sha256"],
            f"Input size or digest changed for {shown!r}")
    return raw


def check_css(raw):
    text = read_text(raw, MAX_STYLE, "stylesheet")
    require(re.fullmatch(r"[\x20-\x7e\t\r\n]+", text) and "\\" not in text,
            "Stylesheet must use unescaped ASCII")
    text = re.sub(r"/\*[^*]*(?:\*(?!/)[^*]*)*\*/", "", text)
    at_rules = re.findall(r"@([A-Za-z-]+)", text)
    require(all(rule == "media" for rule in at_rules) and text.count("@") == len(at_rules),
            "Only media rules are permitted")
    functions = re.findall(r"([\w-]+)\s*\(", text)
    require(all(name in {"media", "and", "or", "not", "var", "calc", "min", "max", "clamp", "rgb", "rgba"} for name in functions),
            "Stylesheet function outside the local profile")
    require(not re.search(r"(?i)\b(?:url|src|behavior|-moz-binding)\s*[:(]", text),
            "External or executable stylesheet resource")


SVG_ATTRS = {
    "svg": {"viewBox", "width", "height", "version", "role", "aria-labelledby"},
    "g": {"transform"}, "title": set(), "desc": set(), "defs": set(),
    "marker": {"viewBox", "refX", "refY", "markerWidth", "markerHeight", "orient", "markerUnits"},
    "rect": {"x", "y", "width", "height", "rx", "ry"},
    "line": {"x1", "y1", "x2", "y2"}, "circle": {"cx", "cy", "r"},
    "ellipse": {"cx", "cy", "rx", "ry"}, "polygon": {"points"}, "polyline": {"points"},
    "path": {"d"}, "text": {"x", "y", "dx", "dy", "text-anchor", "dominant-baseline"},
    "tspan": {"x", "y", "dx", "dy", "text-anchor"},
}
SVG_COMMON = {"id", "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin",
              "stroke-dasharray", "opacity", "font-family", "font-size", "font-weight",
              "marker-end", "marker-start"}
SVG_VALUE = re.compile(r"[A-Za-z0-9_#.,+%() \t\-]+\Z")
SVG_ELEMENTS = {"g", "title", "desc", "rect", "line", "circle", "ellipse", "polygon",
                "polyline", "path", "text", "defs"}
SVG_CHILDREN = {
    "svg": SVG_ELEMENTS, "g": SVG_ELEMENTS - {"defs"}, "defs": {"marker"},
    "marker": {"path", "polygon", "polyline", "line", "rect", "circle", "g"}, "text": {"tspan"},
}

MATH_TOKEN = {"mi", "mn", "mo", "mtext", "ms"}
MATH_ARITY = {"mfrac": 2, "msup": 2, "msub": 2, "msubsup": 3, "mroot": 2, "munder": 2,
              "mover": 2, "munderover": 3}
MATH_TAGS = MATH_TOKEN | MATH_ARITY.keys() | {"math", "mrow", "msqrt", "mtable", "mtr", "mtd", "mspace"}
MATH_ATTRS = {
    "math": {"display", "aria-label"}, "mi": {"mathvariant"}, "mn": {"mathvariant"},
    "mo": {"stretchy", "fence", "separator", "form", "largeop", "movablelimits"},
    "mspace": {"width", "height", "depth"}, "mfrac": {"linethickness"},
}


def math_attributes(tag, attributes):
    require(tag in MATH_TAGS and attributes.keys() <= MATH_ATTRS.get(tag, set()),
            "Unapproved MathML element or attribute")
    for name, value in attributes.items():
        if name == "aria-label":
            require(value.strip() and len(value) <= 400, "Invalid equation alternative")
        else:
            require(re.fullmatch(r"[A-Za-z0-9.%+-]{1,32}", value), "Invalid MathML attribute value")
    if "display" in attributes:
        require(attributes["display"] in {"inline", "block"}, "Invalid MathML display")


def math_children(tag, children, text):
    if tag in MATH_TOKEN | {"mspace"}:
        require(not children and (tag != "mspace" or not text.strip()), "Invalid MathML token")
        return
    require(not text.strip() and children, "Invalid MathML structure")
    if tag in MATH_ARITY:
        require(len(children) == MATH_ARITY[tag], "Wrong MathML operand count")
    if tag in ("mtable", "mtr"):
        row_type = "mtr" if tag == "mtable" else "mtd"
        require(all(child == row_type for child in children), "Invalid MathML table")
    else:
        require(not set(children) & {"math", "mtr", "mtd"}, "Invalid nesting of MathML elements")


def _xml_root(raw, limit, name):
    text = read_text(raw, limit, name)
    if name == "SVG":
        text = re.sub(r'^<\?xml version=["\']1\.0["\'](?: encoding=["\']UTF-8["\'])?\?>', "", text)
    require("<!" not in text and "<?" not in text, f"Declarations outside the {name} profile")
    require(text.count("<") <= 2 * MAX_NODES, f"{name} node limit")
    try:
        return ET.fromstring(text)
    except ET.ParseError as error:
        raise ProfileError(f"Malformed {name}") from error


def render_math(raw, alternative):
    """Validate standalone MathML and emit HTML-embedded MathML with an accessible name."""
    root = _xml_root(raw, MAX_MATH, "MathML")
    require(root.tag == f"{{{MATH_NS}}}math", "Expected namespaced MathML")
    require(isinstance(alternative, str), "Equation alternative text is required")
    require("aria-label" not in root.attrib or root.attrib["aria-label"] == alternative,
            "Equation alternative differs from the MathML name")
    root.set("aria-label", alternative)
    stack = [(root, 1)]
    count = 0
    while stack:
        node, depth = stack.pop()
        count += 1
        require(depth <= MAX_DEPTH and count <= MAX_NODES, "MathML complexity limit")
        require(node.tag.startswith(f"{{{MATH_NS}}}"), "Foreign MathML namespace")
        node.tag = node.tag.removeprefix(f"{{{MATH_NS}}}")
        math_attributes(node.tag, node.attrib)
        children = [child.tag.removeprefix(f"{{{MATH_NS}}}") for child in node]
        math_children(node.tag, children, (node.text or "") + "".join(c.tail or "" for c in node))
        stack.extend((child, depth + 1) for child in reversed(node))
    root.set("xmlns", MATH_NS)
    return ET.tostring(root, encoding="unicode", short_empty_elements=False)


def check_svg(raw):
    root = _xml_root(raw, MAX_SVG, "SVG")
    require(root.tag == f"{{{SVG_NS}}}svg", "Expected namespaced SVG")
    require(root.get("viewBox"), "SVG viewBox is required")
    stack = [(root, 1)]
    tags_by_id = {}
    references = []
    count = 0
    while stack:
        node, depth = stack.pop()
        count += 1
        require(depth <= MAX_DEPTH and count <= MAX_NODES, "SVG complexity limit")
        require(node.tag.startswith(f"{{{SVG_NS}}}"), "Foreign SVG namespace")
        tag = node.tag.removeprefix(f"{{{SVG_NS}}}")
        require(tag in SVG_ATTRS and node.attrib.keys() <= (SVG_ATTRS[tag] | SVG_COMMON),
                "Unapproved SVG element or attribute")
        if node.get("id") is not None:
            identity = node.get("id")
            require(ANCHOR.fullmatch(identity) and identity not in tags_by_id, "Invalid or duplicate SVG ID")
            tags_by_id[identity] = tag
        for name, value in node.attrib.items():
            require(len(value) <= 8_192 and SVG_VALUE.fullmatch(value), "Invalid SVG attribute value")
            if name in ("marker-start", "marker-end"):
                match = re.fullmatch(r"url\(#([A-Za-z][A-Za-z0-9_-]{0,79})\)", value)
                require(match is not None, "SVG marker must refer to a local ID")
                references.append((match[1], {"marker"}))
            elif name == "aria-labelledby":
                references.extend((identity, {"title", "desc"}) for identity in value.split())
            else:
                require(not re.search(r"(?i)url\s*\(", value) and
                        ("(" not in value or name == "transform") and
                        ("#" not in value or name in ("fill", "stroke")),
                        "External or executable SVG attribute")
        allow_text = tag in {"title", "desc", "text", "tspan"}
        require((allow_text or not (node.text or "").strip()) and
                all(allow_text or not (child.tail or "").strip() for child in node),
                "SVG text outside a text element")
        require(all(child.tag.removeprefix(f"{{{SVG_NS}}}") in SVG_CHILDREN.get(tag, set())
                    for child in node), "Invalid SVG nesting")
        stack.extend((child, depth + 1) for child in reversed(node))
    require(all(tags_by_id.get(identity) in kinds for identity, kinds in references),
            "Unavailable SVG internal reference")


HTML_ATTRIBUTES = {
    "html": {"lang"}, "head": set(), "title": set(), "meta": {"charset", "name", "content", "http-equiv"},
    "link": {"rel", "href"}, "body": set(), "header": {"class"},
    "nav": {"aria-label", "class"}, "main": {"class"}, "article": {"class"},
    "section": {"class"}, "footer": {"class"}, "h1": set(), "h2": set(), "h3": set(),
    "p": {"class"}, "span": {"class"}, "div": {"class", "tabindex", "role", "aria-label"},
    "a": {"href", "rel", "class"}, "ul": {"class"}, "ol": {"class"}, "li": set(),
    "em": set(), "strong": set(), "code": set(), "pre": set(), "blockquote": set(), "cite": set(),
    "figure": {"class"}, "figcaption": set(), "img": {"src", "alt", "width", "height"},
    "table": set(), "caption": set(), "thead": set(), "tbody": set(), "tr": set(),
    "th": {"scope"}, "td": set(), "dl": set(), "dt": set(), "dd": set(), "br": set(),
}
VOID = {"meta", "link", "img", "br"}
META_TAGS = {
    frozenset({"charset"}): {"charset": "utf-8"},
    frozenset({"name", "content"}): {"name": "viewport", "content": "width=device-width, initial-scale=1"},
    frozenset({"http-equiv", "content"}): {"http-equiv": "Content-Security-Policy", "content": POLICY},
}


class ReadingHTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.stack = []
        self.anchors = set()
        self.references = []
        self.figures = {}
        self.equations = set()
        self.tags = Counter()
        self.nodes = 0
        self.math = False
        self.doctype = False
        self.meta = set()

    def handle_decl(self, decl):
        require(not self.nodes and not self.doctype and decl.casefold() == "doctype html",
                "Only the HTML doctype is permitted")
        self.doctype = True

    def handle_pi(self, data):
        raise ProfileError("HTML processing instructions are invalid")

    def unknown_decl(self, data):
        raise ProfileError("Unapproved HTML declaration")

    def handle_comment(self, data):
        raise ProfileError("HTML comments are outside the reading profile")

    def handle_startendtag(self, tag, attrs):
        raise ProfileError("Use explicit closes and HTML void elements")

    def handle_starttag(self, tag, attrs):
        self.nodes += 1
        attributes = dict(attrs)
        require(self.nodes <= MAX_NODES and len(self.stack) < MAX_DEPTH, "HTML complexity limit")
        require(len(attrs) == len(attributes) <= 10 and all(
            isinstance(v, str) and len(v) <= 1_024 and
            all(ord(c) >= 32 for c in v) for v in attributes.values()), "Invalid HTML attributes")
        parent = self.stack[-1][0] if self.stack else None
        if tag == "math":
            require(not self.math and parent == "div" and self.stack[-1][3].get("id") and
                    attributes.pop("xmlns", None) == MATH_NS and attributes.get("aria-label"),
                    "Expected a named MathML element")
            identity = self.stack[-1][3]["id"]
            require(identity not in self.equations, "Duplicate equation anchor")
            self.equations.add(identity)
            self.math = True
        if self.math:
            math_attributes(tag, attributes)
        else:
            require(tag in HTML_ATTRIBUTES and attributes.keys() <= HTML_ATTRIBUTES[tag] | {"id"},
                    f"Unapproved HTML element or attribute on {tag!r}")
            self._element(tag, attributes, parent)
        if self.stack and self.math and tag != "math":
            self.stack[-1][1].append(tag)
        if tag not in VOID:
            self.stack.append((tag, [], [], attributes))

    def _element(self, tag, attrs, parent):
        self.tags[tag] += 1
        if tag == "html":
            require(parent is None and self.tags[tag] == 1 and attrs.get("lang") == "en",
                    "Expected one English HTML document")
        else:
            require(parent is not None, "Element outside HTML")
        if tag in {"head", "body"}:
            require(parent == "html" and self.tags[tag] == 1, "Invalid HTML document structure")
            require(self.tags["head"] == 1, "HTML head must precede the body")
        if parent == "html":
            require(tag in ("head", "body"), "Invalid direct HTML child")
        if parent == "head":
            require(tag in ("title", "meta", "link"), "Unapproved element in HTML head")
        if tag in ("title", "meta", "link"):
            require(parent == "head", "Head-only element outside the head")
        if tag == "meta":
            key = frozenset(attrs)
            require(key not in self.meta and META_TAGS.get(key) == attrs, "Unapproved HTML metadata")
            self.meta.add(key)
        if "id" in attrs:
            key = attrs["id"]
            require(ANCHOR.fullmatch(key) and key not in self.anchors, "Invalid or duplicate HTML anchor")
            self.anchors.add(key)
        if "tabindex" in attrs:
            require(attrs["tabindex"] == "0" and attrs.get("role") == "region" and attrs.get("aria-label"),
                    "Invalid reading region focus")
        if tag == "img":
            require(attrs.get("src") and attrs.get("alt", "").strip(), "A figure needs a source and text alternative")
            require(parent == "figure" and self.stack[-1][3].get("id"), "Expected a named figure")
            identity = self.stack[-1][3]["id"]
            require(identity not in self.figures, "Duplicate image in figure")
            self.figures[identity] = attrs["src"]
            self.references.append(("image", attrs["src"]))
        if tag == "link":
            require(attrs.get("rel") == "stylesheet" and attrs.get("href"), "Unapproved automatic load")
            self.references.append(("stylesheet", attrs["href"]))
        if tag == "a":
            require(attrs.get("href") and not any(frame[0] == "a" for frame in self.stack), "Invalid link")
            self.references.append(("navigation", attrs["href"]))

    def handle_endtag(self, tag):
        require(self.stack and self.stack[-1][0] == tag, f"Unbalanced HTML tag {tag!r}")
        _, children, text, _ = self.stack.pop()
        if self.math:
            math_children(tag, children, "".join(text))
            self.math = tag != "math"

    def handle_data(self, data):
        if self.math:
            self.stack[-1][2].append(data)
        elif not self.stack or self.stack[-1][0] in ("html", "head"):
            require(not data.strip(), "Unexpected text in HTML document structure")

    def handle_entityref(self, name):
        require(name + ";" in html5, "Unknown HTML entity")
        self.handle_data(html5[name + ";"])

    def handle_charref(self, name):
        try:
            number = int(name[1:], 16) if name[:1].lower() == "x" else int(name)
        except ValueError as error:
            raise ProfileError("Invalid HTML character reference") from error
        require(32 <= number <= 0x10FFFF and not 0xD800 <= number <= 0xDFFF,
                "Invalid HTML character reference")
        self.handle_data(chr(number))


def read_html(raw):
    parsed = ReadingHTML()
    parsed.feed(read_text(raw, MAX_HTML, "HTML"))
    parsed.close()
    require(not parsed.stack and parsed.doctype and all(
        parsed.tags[tag] == 1 for tag in ("html", "head", "title", "body", "main", "h1", "link")
    ) and parsed.meta == META_TAGS.keys(), "Incomplete reading document")
    return parsed


def check_asset(path, raw, role):
    suffix = Path(path).suffix
    if role == "stylesheet":
        require(suffix == ".css", "Stylesheet target is not CSS")
        check_css(raw)
    elif role == "image":
        require(suffix == ".svg", "Only bounded SVG figures are supported")
        check_svg(raw)
    elif suffix == ".css":
        check_css(raw)
    elif suffix == ".svg":
        check_svg(raw)
    else:
        raise ProfileError(f"Unsupported local asset {path!r}")
