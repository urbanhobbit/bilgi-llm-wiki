#!/usr/bin/env python3
"""
export_polarization.py — bilgi-llm-wiki'deki kutuplaşma kaynaklarını
Zotero'ya hazır bibliyografyaya dönüştürür.

Akış:
  1. raw/articles/*.md frontmatter'ını tarar; başlık/özet/etiketlerde
     polariz-/polaris-/kutuplaş- geçenleri seçer.
  2. DOI'yi bulur: resource URL'si -> gövde metni -> bilinen yayıncı
     URL kalıpları -> Crossref bibliyografik arama (sıkı eşleşme).
  3. DOI'li kayıtların meta verisini Crossref'ten CSL-JSON olarak alır;
     DOI'siz kayıtları wiki bilgisinden kurar.
  4. output/ altına kutuplasma.json (CSL-JSON), kutuplasma.bib, kutuplasma.ris,
     kutuplasma-rapor.md ve kutuplasma.xml (Zotero'nun abone olduğu RSS 1.0
     beslemesi; dergi TOC beslemeleri gibi Dublin Core + PRISM alanlarıyla) yazar.

Kullanım:
  python3 scripts/export_polarization.py [WIKI_KÖKÜ] [--offline] [--feed-url URL] [--all]

  --all  tüm raw/articles için de künye çıkarır: output/kunye.json
         (viz2 makale paneli ve zaman kaydırıcısı bunu okur)

GitHub Action (.github/workflows/kutuplasma-feed.yml) bunu her push'ta çalıştırıp
çıktıları GitHub Pages'e koyar; Zotero > New Feed > From URL ile abone olunur.

Crossref yanıtları output/.crossref-cache.json içinde önbelleğe alınır;
tekrar çalıştırmalar yalnızca yeni kaynaklar için ağa çıkar.
"""
import difflib
import html
import glob
import json
import os
import re
import sys
import time
import unicodedata
from xml.sax.saxutils import escape, quoteattr
import urllib.parse
import urllib.request

import yaml

TOPIC = re.compile(r"polari[sz]|kutupla", re.I)
AFFECTIVE = re.compile(r"affective|affektif|duygusal kutup", re.I)
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"'<>\]\)`]+", re.I)
UA = "bilgi-llm-wiki-export/1.0 (+https://github.com/urbanhobbit/bilgi-llm-wiki)"
TAG = "kutuplasma-wiki"

# Yayıncı URL'sinden doğrudan DOI türetme kuralları
URL_DOI = [
    (re.compile(r"nature\.com/articles/([a-z0-9.\-]+)", re.I), "10.1038/{}"),
    (re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", re.I), "10.48550/arXiv.{}"),
    (re.compile(r"osf\.io/preprints/socarxiv/([a-z0-9]{5})", re.I), "10.31235/osf.io/{}"),
    (re.compile(r"osf\.io/preprints/psyarxiv/([a-z0-9]{5})", re.I), "10.31234/osf.io/{}"),
    (re.compile(r"osf\.io/preprints/[a-z]+/([a-z0-9]{5})", re.I), "10.31219/osf.io/{}"),
]


# ---------------------------------------------------------------- yardımcılar
def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]+", " ", s.lower()).split()


def clean_doi(d):
    d = urllib.parse.unquote(d).rstrip(".,;:`'")
    d = re.sub(r"^(10\.1093/[a-z]+/[a-z0-9]+)/\d{5,}$", r"\1", d, flags=re.I)  # OUP makale no.
    d = re.sub(r"(/full|/abstract|/pdf|/epdf|\.pdf|/meta)$", "", d, flags=re.I)
    return urllib.parse.unquote(d)


def clean_title(t, authors=()):
    """'Başlık — Yazar & Yazar (Dergi, 2008)' / 'Başlık | Euronews' -> 'Başlık'"""
    t = re.sub(r"\s+[—–|]\s+.*$", "", t or "").strip()
    t = re.sub(r"\s+-\s+(\S+\s?){1,3}$", "", t)  # '... - Euronews'
    fams = {w for a in authors for w in norm(a.get("family", ""))}
    m = re.search(r"\s*\(([^()]*)\)$", t)
    if m and (re.search(r"&|,|\bet al|paper|blog|essay|nyt|\d{4}|ekim|aralık|kasım", m.group(1), re.I)
              or fams & set(norm(m.group(1)))):
        t = t[: m.start()]
    return re.sub(r"\s+", " ", t).strip()


def split_authors(s):
    if not s or s.strip().lower() in {"n/a", "unknown", "-", "bilinmiyor"}:
        return []
    s = re.split(r"\s+[—–]\s+|\s+-\s+paylaş", s)[0]          # ek notları at
    m = re.match(r"[^()]*\b(journal|blog|review|magazine)\b[^()]*\(([^()]*;[^()]*)\)", s, re.I)
    if m:                                                        # 'Journal of X (A; B; C)'
        s = m.group(2)
    while re.search(r"\([^()]*\)", s):                          # kurum/rol parantezleri
        s = re.sub(r"\s*\([^()]*\)", "", s)
    s = re.sub(r"\s*\([^)]*$", "", s)                           # kapanmamış parantez
    s = re.sub(r"\bet al\.?|via\s+@\S+|@\S+", "", s)
    parts = re.split(r";|,\s*(?:and|&)\s+|\s+(?:and|&|ve)\s+|,", s)
    out = []
    for p in (x.strip(" .") for x in parts):
        if not p or len(p) > 60:
            continue
        if re.search(r"\b(university|institute|center|centre|lab|team|staff|editors?)\b", p, re.I):
            out.append({"literal": p})
            continue
        bits = p.split()
        # soyadı önekleri: de, van, von, da ...
        i = len(bits) - 1
        while i > 0 and bits[i - 1].lower() in {"de", "van", "von", "da", "del", "der", "di", "le", "la"}:
            i -= 1
        out.append({"family": " ".join(bits[i:]), "given": " ".join(bits[:i])} if i else {"family": p})
    return out


def date_parts(pub):
    m = re.match(r"(\d{4})(?:-(\d{1,2}))?(?:-(\d{1,2}))?", str(pub or ""))
    return {"date-parts": [[int(x) for x in m.groups() if x]]} if m else None


# ---------------------------------------------------------------- Crossref
class Crossref:
    def __init__(self, cache_path, offline=False):
        self.path, self.offline = cache_path, offline
        try:
            self.cache = json.load(open(cache_path, encoding="utf-8"))
        except Exception:
            self.cache = {}

    def save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        json.dump(self.cache, open(self.path, "w", encoding="utf-8"), ensure_ascii=False)

    def _get(self, url, accept="application/json"):
        if url in self.cache:
            return self.cache[url]
        if self.offline:
            return None
        data, final = None, False
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
                with urllib.request.urlopen(req, timeout=30) as r:
                    data = json.loads(r.read().decode("utf-8"))
                final = True
                break
            except urllib.error.HTTPError as e:
                if e.code in (404, 406):  # henüz kayıtlı olmayan DOI: önbelleğe alma, sonra yeniden dene
                    break
                time.sleep(2 * (attempt + 1))
            except Exception:
                time.sleep(2 * (attempt + 1))
        if final:  # yalnızca başarılı yanıtlar önbelleğe girer
            self.cache[url] = data
        time.sleep(0.2)
        return data

    def csl(self, doi):
        """doi.org içerik müzakeresi: Crossref + DataCite (arXiv, OSF, Zenodo) birlikte.
        OSF'nin yeni DOI'leri '_v1' sonekli olabilir; o da denenir."""
        cands = [doi]
        m = re.match(r"10\.312\d\d/osf\.io/([a-z0-9]{5})$", doi, re.I)
        if m:
            cands += ["%s/osf.io/%s_v1" % (p, m.group(1)) for p in ("10.31235", "10.31234", "10.31219")]
        for d in cands:
            c = self._get("https://doi.org/" + urllib.parse.quote(d, safe="/"),
                          "application/vnd.citationstyles.csl+json")
            if c and c.get("title"):
                c["DOI"] = c.get("DOI") or d
                return c
        return None

    def find(self, title, authors):
        """Başlık birebir (≥0.93 benzerlik) ve ilk yazar soyadı tutarsa DOI döndürür."""
        q = title + " " + " ".join(a.get("family", "") for a in authors[:2])
        res = self._get(
            "https://api.crossref.org/works?rows=5&select=DOI,title,author&query.bibliographic="
            + urllib.parse.quote(q)
        )
        if not res:
            return None
        want = " ".join(norm(title))
        fam = {w for a in authors for w in norm(a.get("family", ""))}
        for it in res.get("message", {}).get("items", []):
            got = " ".join(norm(re.sub(r"<[^>]+>", "", (it.get("title") or [""])[0])))
            ratio = difflib.SequenceMatcher(None, want, got).ratio()
            if ratio < 0.93:
                continue
            theirs = {w for a in it.get("author", []) for w in norm(a.get("family", ""))}
            if ratio < 0.98 and fam and theirs and not (fam & theirs):
                continue
            return it["DOI"]
        return None


# ---------------------------------------------------------------- kayıt kurma
def guess_type(url):
    u = (url or "").lower()
    if re.search(r"press\.|/books?/|isbn|bookshop|amazon\.", u):
        return "book"
    if "elgaronline" in u or "/chapter" in u:
        return "chapter"
    if re.search(r"arxiv|ssrn|osf\.io|socarxiv|psyarxiv|preprint", u):
        return "article"  # genre=preprint
    if re.search(r"\.pdf$|/working|/report|/wp\d|policy", u):
        return "report"
    if re.search(r"substack|newsletter|medium\.com|blog", u):
        return "post-weblog"
    if re.search(r"x\.com|twitter\.com|bsky\.app|linkedin\.com", u):
        return "post"
    return "webpage"


def from_wiki(rec):
    url = rec["url"]
    item = {
        "type": guess_type(url),
        "title": rec["title"],
        "author": rec["authors"],
        "URL": url,
    }
    if rec["issued"]:
        item["issued"] = rec["issued"]
    host = urllib.parse.urlparse(url).netloc.replace("www.", "") if url else ""
    if item["type"] in {"webpage", "post-weblog", "report"} and host:
        item["container-title" if item["type"] != "report" else "publisher"] = host
    if item["type"] == "article":
        item["genre"] = "preprint"
    return item


def tidy_crossref(c):
    keep = ("type title container-title author editor issued volume issue page DOI URL "
            "publisher ISBN ISSN genre container-title-short").split()
    out = {k: c[k] for k in keep if c.get(k)}
    for k in ("title", "container-title", "container-title-short", "publisher"):
        if isinstance(out.get(k), list):
            out[k] = out[k][0] if out[k] else ""
        if out.get(k):
            out[k] = html.unescape(re.sub(r"<[^>]+>", "", out[k])).strip().rstrip(" *")
    for role in ("author", "editor"):
        for a in out.get(role, []):
            for part in ("family", "given"):
                if a.get(part, "").isupper() and len(a[part]) > 2:
                    a[part] = a[part].title()
            for junk in ("sequence", "affiliation", "ORCID", "authenticated-orcid"):
                a.pop(junk, None)
    out["type"] = {"book-chapter": "chapter", "monograph": "book", "edited-book": "book",
                   "proceedings-article": "paper-conference", "posted-content": "article",
                   "journal-article": "article-journal", "report-component": "report",
                   "dataset": "dataset"}.get(out.get("type"), out.get("type"))
    if "issued" not in out and c.get("published"):
        out["issued"] = c["published"]
    if c.get("type") in ("posted-content",) or c.get("subtype") == "preprint":
        out["genre"] = "preprint"
    return out


# ---------------------------------------------------------------- dışa aktarım
def citekey(item, used):
    a = (item.get("author") or [{}])[0]
    fam = norm(a.get("family") or a.get("literal") or "anon")
    yr = str(((item.get("issued") or {}).get("date-parts") or [[""]])[0][0] or "nd")
    stop = {"the", "a", "an", "of", "on", "in", "and", "is", "how", "why", "what", "do", "does"}
    w = next((x for x in norm(item.get("title", "")) if x not in stop), "x")
    base = (fam[0] if fam else "anon") + yr + w
    key, n = base, 0
    while key in used:
        n += 1
        key = base + "abcdefghijklmnopqrstuvwxyz"[n - 1]
    used.add(key)
    return key


def name_str(a):
    if a.get("literal"):
        return a["literal"]
    return ", ".join(x for x in (a.get("family"), a.get("given")) if x)


BIB_TYPE = {"article-journal": "article", "article": "misc", "book": "book", "chapter": "incollection",
            "report": "techreport", "webpage": "online", "post-weblog": "online", "post": "online",
            "paper-conference": "inproceedings", "dissertation": "phdthesis"}
RIS_TYPE = {"article-journal": "JOUR", "article": "JOUR", "book": "BOOK", "chapter": "CHAP",
            "report": "RPRT", "webpage": "ELEC", "post-weblog": "BLOG", "post": "ELEC",
            "paper-conference": "CPAPER", "dissertation": "THES"}


def bib_escape(s):
    s = str(s).replace("\\", "\\textbackslash{}")
    for ch in "&%$#_":
        s = s.replace(ch, "\\" + ch)
    return s.replace("{", "\\{").replace("}", "\\}")


def to_bibtex(item):
    t = BIB_TYPE.get(item["type"], "misc")
    dp = ((item.get("issued") or {}).get("date-parts") or [[None]])[0]
    f = {
        "title": bib_escape(item.get("title", "")),
        "author": " and ".join(("{%s}" % bib_escape(a["literal"])) if a.get("literal") else bib_escape(name_str(a))
                               for a in item.get("author", [])),
        "editor": " and ".join(bib_escape(name_str(a)) for a in item.get("editor", [])),
        "year": dp[0] if dp and dp[0] else "",
        "month": dp[1] if dp and len(dp) > 1 else "",
        "journal" if t == "article" else "booktitle" if t in {"incollection", "inproceedings"} else "howpublished":
            bib_escape(item.get("container-title", "")),
        "volume": item.get("volume", ""), "number": item.get("issue", ""),
        "pages": str(item.get("page", "")).replace("-", "--"),
        "publisher" if t != "techreport" else "institution": bib_escape(item.get("publisher", "")),
        "doi": item.get("DOI", ""), "url": item.get("URL", ""),
        "keywords": ", ".join(item.get("_tags", [])),
        "note": bib_escape(item.get("note", "")),
    }
    body = ",\n".join("  %s = {%s}" % (k, v) for k, v in f.items() if v not in ("", None))
    return "@%s{%s,\n%s\n}\n" % (t, item["id"], body)


def to_ris(item):
    L = [("TY", RIS_TYPE.get(item["type"], "GEN")), ("TI", item.get("title", ""))]
    L += [("AU", name_str(a)) for a in item.get("author", [])]
    L += [("ED", name_str(a)) for a in item.get("editor", [])]
    dp = ((item.get("issued") or {}).get("date-parts") or [[None]])[0]
    if dp and dp[0]:
        L.append(("PY", str(dp[0])))
        L.append(("DA", "/".join(str(x).zfill(2) for x in dp) + ("/" * (3 - len(dp)))))
    sp, _, ep = str(item.get("page", "")).partition("-")
    L += [("T2", item.get("container-title", "")), ("VL", item.get("volume", "")), ("IS", item.get("issue", "")),
          ("SP", sp), ("EP", ep), ("PB", item.get("publisher", "")), ("DO", item.get("DOI", "")),
          ("UR", item.get("URL", "")), ("N1", item.get("note", ""))]
    L += [("KW", k) for k in item.get("_tags", [])]
    return "\n".join("%s  - %s" % (k, v) for k, v in L if v) + "\nER  - \n"


FEED_SIZE = 50  # beslemede en son eklenen kaç eser yer alsın


def to_rss(items, feed_url):
    """RSS 1.0 (RDF) + Dublin Core + PRISM — yayıncıların içindekiler beslemeleriyle
    aynı biçim; Zotero bu alanlardan yazar, dergi, DOI vb. künyeyi doldurur."""
    site = feed_url.rsplit("/", 1)[0] + "/"
    recent = sorted(items, key=lambda i: i.get("_added", ""), reverse=True)[:FEED_SIZE]

    def link(i):
        return "https://doi.org/" + i["DOI"] if i.get("DOI") else i.get("URL") or site + "#" + i["id"]

    def el(tag, val):
        return "    <%s>%s</%s>\n" % (tag, escape(str(val)), tag) if val not in ("", None) else ""

    out = ['<?xml version="1.0" encoding="UTF-8"?>\n'
           '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"\n'
           '         xmlns="http://purl.org/rss/1.0/"\n'
           '         xmlns:dc="http://purl.org/dc/elements/1.1/"\n'
           '         xmlns:prism="http://prismstandard.org/namespaces/basic/2.0/">\n',
           "  <channel rdf:about=%s>\n" % quoteattr(feed_url),
           "    <title>bilgi-llm-wiki — Kutuplaşma literatürü</title>\n",
           "    <link>%s</link>\n" % escape(site),
           "    <description>Wiki'ye eklenen kutuplaşma / affective polarization kaynakları "
           "(en yeni %d)</description>\n" % len(recent),
           "    <items><rdf:Seq>\n"]
    out += ["      <rdf:li rdf:resource=%s/>\n" % quoteattr(link(i)) for i in recent]
    out.append("    </rdf:Seq></items>\n  </channel>\n")
    for i in recent:
        dp = ((i.get("issued") or {}).get("date-parts") or [[None]])[0]
        date = "-".join(str(x).zfill(2) for x in dp) if dp and dp[0] else ""
        sp, _, ep = str(i.get("page", "")).partition("-")
        desc = i.get("_desc", "") + "\n\n" + i.get("note", "")
        out.append("  <item rdf:about=%s>\n" % quoteattr(link(i)))
        out.append(el("title", i.get("title", "")) + el("link", link(i)) + el("description", desc.strip()))
        out += [el("dc:creator", name_str(a)) for a in i.get("author", [])]
        out.append(el("dc:date", date) + el("prism:coverDate", date)
                   + el("dc:identifier", "doi:" + i["DOI"] if i.get("DOI") else "")
                   + el("prism:doi", i.get("DOI", ""))
                   + el("prism:publicationName", i.get("container-title", ""))
                   + el("prism:volume", i.get("volume", "")) + el("prism:number", i.get("issue", ""))
                   + el("prism:startingPage", sp) + el("prism:endingPage", ep)
                   + el("dc:publisher", i.get("publisher", "")))
        out += [el("dc:subject", t) for t in i.get("_tags", [])]
        out.append("  </item>\n")
    out.append("</rdf:RDF>\n")
    return "".join(out)


def write_kunye(recs, path):
    """viz2 için sade künye sözlüğü: wiki düğüm kimliği (raw/articles/… .md'siz) -> künye.
    a = yazarlar [soyad, ad] ya da kurum adı; y = yayın tarihi parçaları; ad = wiki'ye eklenme."""
    def slim(i, r):
        dp = ((i.get("issued") or {}).get("date-parts") or [[]])[0]
        k = {"ty": i.get("type"), "t": i.get("title", ""),
             "a": [a["literal"] if a.get("literal") else [a.get("family", ""), a.get("given", "")]
                   for a in i.get("author", [])],
             "y": [x for x in dp if x], "c": i.get("container-title", ""), "v": i.get("volume", ""),
             "n": i.get("issue", ""), "p": i.get("page", ""), "pb": i.get("publisher", ""),
             "doi": i.get("DOI", ""), "u": i.get("URL", ""), "s": i["_src"][0], "ad": r["added"][:10]}
        return {x: v for x, v in k.items() if v not in ("", [], None)}
    data = {"generated": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
            "items": {r["path"][:-3]: slim(r["_item"], r) for r in recs if r.get("_item")}}
    json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("kunye.json:", len(data["items"]), "makale,", os.path.getsize(path) // 1024, "KB")


def summary_of(body):
    """Gövdedeki '## Summary' bölümünün tamamı (frontmatter description çoğunlukla '...' ile kesik önizleme)."""
    m = re.search(r"^## Summary\s*\n([\s\S]*?)(?=^## |\Z)", body, re.M)
    return re.sub(r"[ \t]+", " ", m.group(1)).strip() if m else ""


# ---------------------------------------------------------------- ana akış
def load_sources(root):
    recs = []
    for f in sorted(glob.glob(os.path.join(root, "raw", "articles", "*.md"))):
        text = open(f, encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---", text, re.S)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except Exception:
            continue
        hay = " ".join([str(fm.get("title", "")), str(fm.get("description", "")),
                        " ".join(map(str, fm.get("tags") or []))])
        body = text[m.end():]
        au = re.search(r"\*\*Author\(s\):\*\*\s*(.+)", body)
        url = str(fm.get("resource") or "").strip()
        doi = None
        for cand in (url, body):
            d = DOI_RE.search(cand)
            if d:
                doi = clean_doi(d.group(0))
                break
        if not doi:
            for rx, tpl in URL_DOI:
                mm = rx.search(url)
                if mm:
                    doi = tpl.format(mm.group(1))
                    break
        recs.append({
            "path": os.path.relpath(f, root).replace(os.sep, "/"),
            "authors": (authors := split_authors(au.group(1) if au else "")),
            "title": clean_title(str(fm.get("title", "")), authors),
            "issued": date_parts(fm.get("published")),
            "url": url,
            "doi": doi,
            "topic": bool(TOPIC.search(hay)),
            "affective": bool(AFFECTIVE.search(hay)),
            "added": str(fm.get("timestamp", "")),
            "desc": summary_of(body) or re.sub(r"\s+", " ", str(fm.get("description") or "")).strip(),
        })
    return recs


def main():
    argv = sys.argv[1:]
    feed_url = None
    if "--feed-url" in argv:
        i = argv.index("--feed-url")
        feed_url = argv[i + 1]
        del argv[i:i + 2]
    args = [a for a in argv if not a.startswith("--")]
    root = os.path.abspath(args[0] if args else ".")
    out = os.path.join(root, "output")
    os.makedirs(out, exist_ok=True)
    cr = Crossref(os.path.join(out, ".crossref-cache.json"), offline="--offline" in sys.argv)

    everything = "--all" in sys.argv
    recs = [r for r in load_sources(root) if everything or r["topic"]]
    stats = {"kaynak": sum(r["topic"] for r in recs), "doi_wiki": 0, "doi_arama": 0, "crossref": 0, "wiki": 0}
    by_key, all_items, used = {}, [], set()
    for n, r in enumerate(recs, 1):
        found = False
        if not r["doi"] and r["title"]:
            r["doi"] = cr.find(r["title"], r["authors"])
            found = bool(r["doi"])
        if r["topic"]:
            if r["doi"] and not found:
                stats["doi_wiki"] += 1
            if found:
                stats["doi_arama"] += 1
        c = cr.csl(r["doi"]) if r["doi"] else None
        if c and c.get("title"):
            item, src = tidy_crossref(c), "crossref"
        else:
            item, src = from_wiki(r), "wiki"
            if r["doi"]:
                item["DOI"] = r["doi"]
        if r["topic"]:
            stats[src] += 1
        dkey = (item.get("DOI") or "").lower() or item.get("URL") or r["path"]
        tags = [TAG, "affective-polarization" if r["affective"] else "polarization"] if r["topic"] else []
        if dkey in by_key:  # aynı eser birden çok wiki dosyasında
            prev = by_key[dkey]
            prev["note"] += "\nwiki: " + r["path"]
            prev["_tags"] = sorted(set(prev["_tags"]) | set(tags))
            prev["_topic"] = prev["_topic"] or r["topic"]
            r["_item"] = prev
            continue
        item["note"] = "wiki: " + r["path"]
        item["_tags"] = tags
        item["_topic"] = r["topic"]
        item["_src"] = src
        item["_added"] = r["added"]
        item["_desc"] = r["desc"]
        r["_item"] = item
        by_key[dkey] = item
        all_items.append(item)
        if n % 200 == 0:
            cr.save()
            print("  …%d/%d" % (n, len(recs)), file=sys.stderr, flush=True)
    cr.save()

    if everything:
        write_kunye(recs, os.path.join(out, "kunye.json"))
    items = [i for i in all_items if i["_topic"]]
    for i in items:
        i["id"] = citekey(i, used)
    items.sort(key=lambda i: i["id"])
    csl = [{k: v for k, v in i.items() if not k.startswith("_")} | {"keyword": ", ".join(i["_tags"])} for i in items]
    json.dump(csl, open(os.path.join(out, "kutuplasma.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(out, "kutuplasma.bib"), "w", encoding="utf-8").write("\n".join(map(to_bibtex, items)))
    open(os.path.join(out, "kutuplasma.ris"), "w", encoding="utf-8").write("\n".join(map(to_ris, items)))

    feed_url = feed_url or "https://%s.github.io/%s/kutuplasma.xml" % tuple(
        os.environ.get("GITHUB_REPOSITORY", "urbanhobbit/bilgi-llm-wiki").split("/"))
    open(os.path.join(out, "kutuplasma.xml"), "w", encoding="utf-8").write(to_rss(items, feed_url))
    weak = [i for i in items if i["_src"] == "wiki"]
    lines = ["# Kutuplaşma bibliyografyası — dışa aktarım raporu", "",
             "- Wiki kaynağı: %d dosya → %d tekil eser" % (stats["kaynak"], len(items)),
             "- DOI: wiki'de %d, Crossref aramasıyla bulunan %d" % (stats["doi_wiki"], stats["doi_arama"]),
             "- Meta veri: Crossref %d, wiki %d" % (sum(i["_src"] == "crossref" for i in items), len(weak)),
             "- Affective: %d" % sum("affective-polarization" in i["_tags"] for i in items), "",
             "## Elle gözden geçirilmesi önerilenler (meta veri wiki'den)", ""]
    for i in weak:
        flag = [] if i.get("author") else ["yazar yok"]
        flag += [] if i.get("issued") else ["tarih yok"]
        lines.append("- `%s` [%s] %s%s" % (i["id"], i["type"], i.get("title", ""),
                                            " — **" + ", ".join(flag) + "**" if flag else ""))
    open(os.path.join(out, "kutuplasma-rapor.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(json.dumps(stats, ensure_ascii=False), "| tekil eser:", len(items), "| wiki-kaynaklı:", len(weak))


if __name__ == "__main__":
    main()
