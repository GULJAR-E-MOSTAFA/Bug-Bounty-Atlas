#!/usr/bin/env python3
"""Atlas builder: parse upstream awesome-lists -> normalize, dedupe, classify -> data + docs + site."""
import re, json, csv, hashlib, collections, pathlib, datetime
from urllib.parse import urlparse, parse_qsl, urlencode

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"

# ---------- taxonomy ----------
CATS = {
 "xss": ("Cross-Site Scripting (XSS)", "web"),
 "csrf": ("Cross-Site Request Forgery (CSRF)", "web"),
 "clickjacking": ("Clickjacking / UI Redressing", "web"),
 "lfi": ("Local File Inclusion / Path Traversal", "web"),
 "subdomain-takeover": ("Subdomain Takeover", "recon"),
 "dos": ("Denial of Service", "web"),
 "auth-bypass": ("Authentication Bypass", "auth"),
 "sqli": ("SQL / NoSQL Injection", "injection"),
 "idor": ("IDOR / Broken Access Control", "auth"),
 "2fa": ("2FA / MFA Issues", "auth"),
 "cors": ("CORS Misconfiguration", "web"),
 "ssrf": ("Server-Side Request Forgery", "injection"),
 "race-condition": ("Race Conditions", "logic"),
 "rce": ("Remote Code Execution", "injection"),
 "deserialization": ("Deserialization", "injection"),
 "buffer-overflow": ("Memory Corruption / Buffer Overflow", "binary"),
 "android": ("Android / Mobile", "mobile"),
 "brute-force": ("Brute Force / Rate Limiting", "auth"),
 "oauth-tokens": ("OAuth & Token Theft", "auth"),
 "saml-sso": ("SAML / SSO", "auth"),
 "xxe": ("XXE / XML Attacks", "injection"),
 "file-upload": ("Unrestricted File Upload", "web"),
 "business-logic": ("Business Logic Flaws", "logic"),
 "payments": ("Payments & Money Flaws", "logic"),
 "header-injection": ("HTTP Header / CRLF / Host Injection", "web"),
 "request-smuggling": ("HTTP Request Smuggling / Cache Attacks", "web"),
 "open-redirect": ("Open Redirect", "web"),
 "xssi": ("XSSI / Data Leakage", "web"),
 "email": ("Email-Related Issues", "web"),
 "smart-contracts": ("Smart Contracts / Web3", "web3"),
 "info-disclosure": ("Information Disclosure / Secrets", "recon"),
 "browser-client": ("Browser / Client-Side / Electron", "web"),
 "methodology": ("Methodology, Cheatsheets & Getting Started", "learn"),
 "misc": ("Miscellaneous Writeups", "misc"),
}
SECTION_MAP = [  # (regex on upstream header, category)
 (r"cross.site scripting|^xss$", "xss"), (r"request forgery \(csrf\)|^csrf", "csrf"),
 (r"clickjack", "clickjacking"), (r"local file inclusion|^20\d\d local file", "lfi"),
 (r"subdomain takeover", "subdomain-takeover"), (r"denial of service", "dos"),
 (r"authentication bypass", "auth-bypass"), (r"sql injection", "sqli"),
 (r"direct object reference", "idor"), (r"2fa", "2fa"), (r"cors", "cors"),
 (r"server.side request forgery", "ssrf"), (r"race condition", "race-condition"),
 (r"remote code execution", "rce"), (r"deserializ", "deserialization"),
 (r"image ?tragick", "rce"), (r"buffer overflow", "buffer-overflow"),
 (r"android", "android"), (r"brute force", "brute-force"),
 (r"access token|oauth", "oauth-tokens"), (r"xxe|xml entity", "xxe"),
 (r"file upload", "file-upload"), (r"business logic", "business-logic"),
 (r"money", "payments"), (r"header injection", "header-injection"),
 (r"xssi", "xssi"), (r"email", "email"),
]
KEYWORDS = [  # applied to title+url for reclassification of misc / sanity
 (r"\bsaml\b|\bsso\b", "saml-sso"), (r"oauth|access token|openid", "oauth-tokens"),
 (r"smuggl|cache (poison|decept)|web cache", "request-smuggling"),
 (r"open redirect", "open-redirect"), (r"crlf|host header|header injection", "header-injection"),
 (r"\bxxe\b|xml (external|entity)", "xxe"), (r"nosql|mongo|sql ?i\b|sql injection", "sqli"),
 (r"\bssrf\b|server.side request", "ssrf"), (r"\brce\b|remote code|command injection|deserial", "rce"),
 (r"\bidor\b|direct object|access control|privilege escalation", "idor"),
 (r"\bcors\b", "cors"), (r"\bcsrf\b", "csrf"), (r"\bxss\b|script gadget|\bcsp\b", "xss"),
 (r"subdomain takeover|dangling", "subdomain-takeover"), (r"race condition", "race-condition"),
 (r"file upload", "file-upload"), (r"smart contract|solidity|ethereum|web3|dasp", "smart-contracts"),
 (r"electron|browser (security|exploit)", "browser-client"), (r"\bapk\b|android|ios app|mobile", "android"),
 (r"paypal|payment|stripe|price manip", "payments"), (r"2fa|two.factor|mfa", "2fa"),
 (r"cheat ?sheet|methodolog|getting started|checklist|\b101\b", "methodology"),
 (r"source code (dump|leak)|\.git\b|exposed|leak|secret|api key|credential", "info-disclosure"),
 (r"lfi|path traversal|file inclusion", "lfi"), (r"\bdos\b|denial of service", "dos"),
 (r"business logic", "business-logic"), (r"clickjack", "clickjacking"),
]

TRACK = re.compile(r"utm_[a-z]+|fbclid|gclid|ref|source|mc_[a-z]+", re.I)
def norm_url(u):
    u = u.strip().strip("<>")
    p = urlparse(u)
    host = p.netloc.lower().removeprefix("www.")
    path = p.path.rstrip("/")
    q = urlencode([(k, v) for k, v in parse_qsl(p.query) if not TRACK.fullmatch(k)])
    return f"{host}{path}" + (f"?{q}" if q else "")

LINK = re.compile(r"^\s*[-*]\s+\[(?P<t>.+?)\]\((?P<u>[^)\s]+)\)\s*(?P<rest>.*)$")
HDR = re.compile(r"^(#{1,6})\s+(.*?)\s*$")

def classify(header, title, url):
    h = re.sub(r"\(.*?\)", lambda m: m.group(0), header.lower())
    for rx, cat in SECTION_MAP:
        if re.search(rx, h):
            return cat
    if re.search(r"miscellaneous|^misc", h) or True:
        t = f"{title} {url}".lower()
        for rx, cat in KEYWORDS:
            if re.search(rx, t):
                return cat
    return "misc"

def parse(path, source, kind_of):
    out, header = [], ""
    stop = False
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        m = HDR.match(line)
        if m:
            header = re.sub(r"[`*]", "", m.group(2)); stop = header.lower() in {"contributing", "maintainers", "license", "table of contents", "contents"}
            continue
        if stop or line.startswith("  ") and not LINK.match(line.lstrip()) :
            continue
        m = LINK.match(line)
        if not m or line.startswith("    "):
            continue
        t, u, rest = m["t"].strip(), m["u"], m["rest"]
        if u.startswith("#") or u.startswith("mailto:") and kind_of(header) != "program":
            continue
        kind = kind_of(header)
        by = re.search(r"\bby\s+(.+?)\s*$", rest, re.I) or re.search(r"\s-\s+by\s+\[(.+?)\]", rest)
        out.append(dict(title=t, url=u, source=source, upstream_section=header, kind=kind,
                        author=(by.group(1).strip() if by else None)))
    return out

def kind_A(h): return "writeup"
def kind_B(h): return "writeup"
def kind_C(h):
    h = h.lower()
    if "platform" in h: return "platform"
    if "program" in h: return "program"
    if "write ups" in h or "authors" in h: return "author"
    if "getting started" in h: return "learn"
    if "aggregator" in h: return "platform"
    return "resource"

def enrich(e):
    u = e["url"]; p = urlparse(u)
    e["host"] = p.netloc.lower().removeprefix("www.")
    t = e["title"]
    m = re.search(r"/(20[012]\d)/", u) or re.search(r"\b(20[012]\d)\b", t)
    e["year"] = int(m.group(1)) if m else None
    b = re.findall(r"\$\s?([\d,]{3,9})", t)
    e["bounty_usd"] = max((int(x.replace(",", "")) for x in b if x.replace(",", "").isdigit()), default=None)
    h = e["host"]
    e["origin"] = ("hackerone" if "hackerone.com" in h else "bugcrowd" if "bugcrowd" in h else "medium" if "medium.com" in h
                   else "github" if "github.com" in h else "youtube" if "youtube" in h or "youtu.be" in h
                   else "pdf" if u.lower().endswith(".pdf") else "blog")
    e["id"] = hashlib.sha1(norm_url(u).encode()).hexdigest()[:10]
    return e

def main():
    raw = []
    raw += parse(SRC / "Awesome-Bugbounty-Writeups.README.md", "Awesome-Bugbounty-Writeups", kind_A)
    raw += parse(SRC / "bug-bounty-reference.README.md", "bug-bounty-reference", kind_B)
    raw += parse(SRC / "awesome-bug-bounty.README.md", "awesome-bug-bounty", kind_C)
    merged = collections.OrderedDict()
    for e in raw:
        k = norm_url(e["url"])
        if k in merged:
            m = merged[k]
            if e["source"] not in m["sources"]: m["sources"].append(e["source"])
            m["author"] = m["author"] or e["author"]
            continue
        e = enrich(e)
        e["sources"] = [e.pop("source")]
        if e["kind"] == "writeup":
            e["category"] = classify(e["upstream_section"], e["title"], e["url"])
        elif e["kind"] == "learn": e["category"] = "methodology"
        else: e["category"] = e["kind"]
        e["tags"] = sorted({c for rx, c in KEYWORDS if re.search(rx, f"{e['title']} {e['url']}".lower())} - {e["category"]})
        merged[k] = e
    entries = list(merged.values())
    # confidence: listed by >1 upstream
    for e in entries: e["curated_score"] = len(e["sources"]) + (1 if e["bounty_usd"] else 0)

    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data/entries.json").write_text(json.dumps(entries, indent=1, ensure_ascii=False))
    with open(ROOT / "data/entries.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["id","kind","category","title","url","host","year","bounty_usd","author","sources","tags"])
        for e in entries: w.writerow([e["id"],e["kind"],e["category"],e["title"],e["url"],e["host"],e["year"] or "",e["bounty_usd"] or "",e["author"] or "","|".join(e["sources"]),"|".join(e["tags"])])
    progs = [e for e in entries if e["kind"] == "program"]
    (ROOT / "data/programs.json").write_text(json.dumps(progs, indent=1, ensure_ascii=False))

    # per-category docs
    cdir = ROOT / "docs/categories"
    for f in cdir.glob("*.md"): f.unlink()
    wr = [e for e in entries if e["kind"] in ("writeup", "learn")]
    bycat = collections.defaultdict(list)
    for e in wr: bycat[e["category"]].append(e)
    for c, (name, grp) in CATS.items():
        items = sorted(bycat.get(c, []), key=lambda e: (-e["curated_score"], -(e["bounty_usd"] or 0), e["title"].lower()))
        if not items: continue
        L = [f"# {name}", "", f"> {len(items)} resources · group: `{grp}` · see also [playbook](../playbooks/{c}.md)" if (ROOT/f"docs/playbooks/{c}.md").exists() else f"> {len(items)} resources · group: `{grp}`", ""]
        top = [e for e in items if e["bounty_usd"]][:10]
        if top:
            L += ["## 💰 Highest-paying reports", ""] + [f"- **${e['bounty_usd']:,}** — [{e['title']}]({e['url']})" for e in top] + [""]
        L += ["## All resources", ""]
        for e in items:
            badge = " ⭐" if len(e["sources"]) > 1 else ""
            yr = f" `{e['year']}`" if e["year"] else ""
            by = f" — _{e['author']}_" if e["author"] else ""
            L.append(f"- [{e['title']}]({e['url']}){by}{yr}{badge}")
        (cdir / f"{c}.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    # programs + platforms docs
    plats = [e for e in entries if e["kind"] == "platform"]
    P = ["# Platforms & Programs", "", f"{len(plats)} platforms · {len(progs)} programs. Always re-read each program's scope and policy before testing.", "", "## Platforms", ""]
    P += [f"- [{e['title']}]({e['url']})" for e in plats] + ["", "## Programs (A–Z)", ""]
    cur = ""
    for e in sorted(progs, key=lambda e: e["title"].lower()):
        l = e["title"][:1].upper()
        if l != cur: cur = l; P += [f"\n### {l}\n"]
        kind = "email" if e["url"].startswith("mailto:") else e["origin"]
        P.append(f"- [{e['title']}]({e['url']}) · {kind}")
    (ROOT / "docs/programs.md").write_text("\n".join(P) + "\n", encoding="utf-8")

    # stats
    st = collections.Counter(e["category"] for e in wr)
    stats = dict(total=len(entries), raw=len(raw), duplicates_removed=len(raw)-len(entries),
                 writeups=len(wr), programs=len(progs), platforms=len(plats),
                 authors=sum(e["kind"]=="author" for e in entries),
                 multi_source=sum(len(e["sources"])>1 for e in entries),
                 total_bounty_usd_mentioned=sum(e["bounty_usd"] or 0 for e in entries),
                 by_category=dict(st.most_common()), built=datetime.date.today().isoformat())
    (ROOT / "data/stats.json").write_text(json.dumps(stats, indent=1))

    # README
    rows = "\n".join(f"| [{CATS[c][0]}](docs/categories/{c}.md) | {n} | {CATS[c][1]} |" for c, n in st.most_common())
    readme = (ROOT / "scripts/README.template.md").read_text(encoding="utf-8")
    for k, v in dict(TOTAL=stats["total"], RAW=stats["raw"], DUPES=stats["duplicates_removed"], WRITEUPS=stats["writeups"],
                     PROGRAMS=stats["programs"], PLATFORMS=stats["platforms"], MULTI=stats["multi_source"],
                     TABLE=rows, BUILT=stats["built"]).items():
        readme = readme.replace("{{%s}}" % k, str(v))
    (ROOT / "README.md").write_text(readme, encoding="utf-8")

    # site
    tpl = (ROOT / "scripts/site.template.html").read_text(encoding="utf-8")
    slim = [{k: e[k] for k in ("id","title","url","host","category","kind","year","bounty_usd","author","sources","tags","origin")} for e in entries if e["kind"] != "program"]
    prog = [{"t": e["title"], "u": e["url"]} for e in progs]
    html = (tpl.replace("/*DATA*/[]", json.dumps(slim, ensure_ascii=False).replace("</", "<\\/"))
               .replace("/*PROGS*/[]", json.dumps(prog, ensure_ascii=False).replace("</", "<\\/"))
               .replace("/*CATS*/{}", json.dumps({k: v[0] for k, v in CATS.items()}))
               .replace("/*STATS*/{}", json.dumps({k: v for k, v in stats.items() if k != "by_category"})))
    (ROOT / "site/index.html").write_text(html, encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "by_category"}, indent=1)); print(dict(st.most_common()))

if __name__ == "__main__":
    main()
