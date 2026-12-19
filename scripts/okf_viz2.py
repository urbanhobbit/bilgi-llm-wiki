#!/usr/bin/env python3
"""OKF viz2 — okunabilir KURATOR wiki haritası.

v1'e göre farklar:
  • düğüm tipleri normalize (raw/Article/Source → tek tip), renk paleti sade
  • KÜME-BAZLI deterministik yerleşim (kavramlar iç halka, makaleler kendi
    kavramının etrafında yelpaze) — v1'deki kuvvet simülasyonu yerine O(n),
    saniyeler içinde yeniden üretilebilir
  • kenarlar SINIFLANDIRILMIŞ (concept / entity / sibling / related / body) →
    "yayıncı kardeşi" gürültüsü varsayılan olarak kapalı
  • log ölçekli düğüm boyutu, zoom'a bağlı etiketler, komşuluk vurgusu,
    arama, katman/sınıf filtreleri, derin link (#n=...), PNG indirme,
    "/wiki" atlaması, sağlık paneli (izole/ayni-başlık/hub/kavramsız makale)
  • gövdeler assets/bodies2.json'a ayrıldı → ilk yük hafif

Üretir:  bundle2.json, bodies2.json, viz2.html   (~birkaç saniye)
"""
import re, json, math, pathlib, datetime, collections

WIKI = pathlib.Path('/home/E/bilgi-llm-wiki')
ASSETS = WIKI / 'assets'
MAX_BODY = 2_000_000  # eski: 6000 — govde kirpma kaldirildi (viz2 zaten tam .md cekebiliyor)
MAX_BODY_CONCEPT = 2_000_000
NEW_DAYS = 21

TYPE_MAP = {
    'raw': 'raw_article', 'Article': 'raw_article', 'raw_article': 'raw_article',
    'concept': 'concept', 'Concept': 'concept',
    'entity': 'entity', 'Entity': 'entity',
    'source': 'source', 'Source': 'source',
    'weekly-pulse': 'bulletin', 'weekly-pulse-issue': 'bulletin',
    'query': 'query', 'comparison': 'comparison', 'note': 'note',
}
COLORS = {
    'concept': '#a78bfa', 'entity': '#60a5fa', 'raw_article': '#34d399',
    'bulletin': '#fbbf24', 'reference': '#22d3ee', 'source': '#818cf8',
    'query': '#f472b6', 'comparison': '#fb923c', 'note': '#94a3b8',
}
LABELS_TR = {
    'concept': 'Kavram', 'entity': 'Kurum/Kişi', 'raw_article': 'Makale',
    'bulletin': 'Bülten', 'reference': 'Referans seti', 'source': 'Kaynak',
    'query': 'Sorgu', 'comparison': 'Karşılaştırma', 'note': 'Not',
}
XREF = re.compile(r'\n---\n\n## 🔗 İlgili Bağlantılar')
SEC = re.compile(r'^### (🧠 İlgili Kavramlar|🏛 İlgili Kurum/Kişiler|📄 Aynı Kaynaktan|📄 İlgili Makaleler)\s*$', re.M)
SEC_KIND = {'🧠 İlgili Kavramlar': 'concept', '🏛 İlgili Kurum/Kişiler': 'entity',
            '📄 Aynı Kaynaktan': 'sibling', '📄 İlgili Makaleler': 'related'}
SKIP_NAMES = {'index.md', 'log.md', 'README.md', 'SCHEMA.md'}


def read_fm(content):
    m = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not m:
        return {}
    try:
        import yaml
        fm = yaml.safe_load(m.group(1)) or {}
        return fm if isinstance(fm, dict) else {}
    except Exception:
        return {}


def node_date(f, fm):
    for k in ('published', 'date', 'timestamp'):
        v = str(fm.get(k) or '')
        m = re.match(r'(\d{4})-(\d{2})-(\d{2})', v)
        if m:
            try:
                return datetime.date(*map(int, m.groups()))
            except ValueError:
                pass
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', f.name)
    if m:
        try:
            return datetime.date(*map(int, m.groups()))
        except ValueError:
            pass
    return datetime.date.fromtimestamp(f.stat().st_mtime)


def main():
    files = []
    for f in sorted(WIKI.rglob('*.md')):
        rel = str(f.relative_to(WIKI))
        if f.name in SKIP_NAMES or rel.startswith('_duplicates/') or rel.startswith('assets/'):
            continue
        if '.obsidian' in rel or '.claude' in rel or '/vendor/' in rel or rel.startswith('.venv'):
            continue
        # okf-bundle/ ayri bir export; buradaki .md'ler wiki dugumu degil,
        # bundle'a eklenirse 112 hayalet "reference" dugumu olusuyor.
        if rel.startswith('okf-bundle/'):
            continue
        files.append((f, rel))

    fmap = {}
    for f, rel in files:
        fmap[rel.replace('.md', '')] = rel
        fmap[f.stem] = rel
        fmap[f.name] = rel

    nodes, bodies, edges, eset = [], {}, [], set()
    for f, rel in files:
        content = f.read_text(encoding='utf-8', errors='replace')
        raw_body = re.sub(r'^---.*?---\s*', '', content, count=1, flags=re.DOTALL).strip()
        fm = read_fm(content)
        d0 = rel.split('/')[0]
        otype = TYPE_MAP.get(str(fm.get('type') or '').strip(), None)
        if otype is None:
            otype = {'concepts': 'concept', 'entities': 'entity', 'raw': 'raw_article',
                     'comparisons': 'comparison', 'queries': 'query', 'sources': 'source'}.get(d0, 'note')
        if d0 == 'okf-bundle':
            otype = 'reference'
        nid = rel.replace('.md', '')
        label = (str(fm.get('title') or f.stem.replace('-', ' ').replace('_', ' ')).strip())[:70]
        tags = fm.get('tags') or []
        roles = fm.get('roles') or []
        desc = str(fm.get('description') or '').strip()
        # frontmatter'da kirpilmis (... ile biten) description varsa govdedeki Summary'den al
        if (not desc) or desc.rstrip().endswith('...') or desc.rstrip().endswith('…'):
            m = re.search(r'##\s*Summary\s*\n+(.+?)(?:\n##|\n###|\Z)', raw_body, re.S)
            if m:
                cand = re.sub(r'\s+', ' ', m.group(1)).strip()
                if len(cand) > len(desc.replace('...', '').replace('…', '')):
                    desc = cand
        nodes.append({'data': {
            'id': nid, 'label': label, 'type': otype, 'color': COLORS.get(otype, '#94a3b8'),
            'description': desc,
            'resource': str(fm.get('resource') or ''), 'tags': tags if isinstance(tags, list) else [tags],
            'roles': roles if isinstance(roles, list) else [roles],
            'date': node_date(f, fm).isoformat(),
        }})
        bodies[nid] = raw_body[:MAX_BODY_CONCEPT if otype in ('concept', 'entity', 'reference') else MAX_BODY]

        # ── wikilink'leri bölüme göre sınıflandır ──
        main_part = XREF.split(raw_body)[0]
        chunks = [('body', main_part)]
        if '## 🔗 İlgili Bağlantılar' in raw_body:
            xr = raw_body.split('## 🔗 İlgili Bağlantılar', 1)[1]
            marks = list(SEC.finditer(xr))
            for i, m in enumerate(marks):
                end = marks[i + 1].start() if i + 1 < len(marks) else len(xr)
                chunks.append((SEC_KIND.get(m.group(1), 'body'), xr[m.end():end]))
        for kind, text in chunks:
            for m in re.finditer(r'\[\[([^\]]+?)\]\]', text[:20000]):
                t = m.group(1).split('|')[0].strip()
                target = fmap.get(t) or fmap.get(t.replace('.md', '')) or fmap.get(t + '.md')
                if not target:
                    continue
                tid = target.replace('.md', '')
                if tid == nid:
                    continue
                k = (kind, nid, tid)
                if k in eset:
                    continue
                eset.add(k)
                edges.append({'data': {'id': f'{nid}__{tid}__{kind}', 'source': nid,
                                       'target': tid, 'kind': kind}})

    byid = {n['data']['id']: n['data'] for n in nodes}
    # kendine dönen/olmayan hedefleri at
    edges = [e for e in edges if e['data']['source'] in byid and e['data']['target'] in byid]

    deg = collections.Counter()
    nbr_concept = collections.defaultdict(list)
    kind_cnt = collections.Counter(e['data']['kind'] for e in edges)
    for e in edges:
        s, t, k = e['data']['source'], e['data']['target'], e['data']['kind']
        deg[s] += 1; deg[t] += 1
        if k == 'concept':
            if byid[t]['type'] == 'concept':
                nbr_concept[s].append(t)
            if byid[s]['type'] == 'concept':
                nbr_concept[t].append(s)

    titles = collections.Counter(n['data']['label'] for n in nodes)
    today = datetime.date.today()

    for n in nodes:
        d = n['data']
        dg = deg.get(d['id'], 0)
        d['degree'] = dg
        d['size'] = round(14 + 26 * math.log1p(dg) / math.log1p(300), 1)
        if d['type'] == 'concept':
            d['size'] = round(16 + 30 * math.log1p(dg) / math.log1p(300), 1)
        d['isolated'] = dg == 0
        d['dupe'] = titles[d['label']] > 1
        d['tmx'] = 0; d['tmy'] = 0            # etiket kaydırma varsayılanı (radyal halkalarda doldurulur)
        lim = {'concept': 34, 'entity': 24, 'bulletin': 22, 'reference': 22}.get(d['type'], 26)
        d['short'] = d['label'] if len(d['label']) <= lim else d['label'][:lim - 1].rstrip() + '…'
        try:
            d['new'] = (today - datetime.date.fromisoformat(d['date'])).days <= NEW_DAYS
        except Exception:
            d['new'] = False
        if not d['new']:
            del d['new']          # cytoscape [ ?new ] = "attribute exists" → sadece yenilerde bulunsun
        d['n_concepts'] = len(nbr_concept.get(d['id'], ()))

    # ── KÜME-BAZLI YERLEŞİM ───────────────────────────────────────────────────
    concepts = sorted([n['data'] for n in nodes if n['data']['type'] == 'concept'],
                      key=lambda d: -d['degree'])
    # iki iç içe halka → etiketler için aralarında ~2x boşluk
    ang = {}
    for i, d in enumerate(concepts):
        a = 2 * math.pi * i / max(1, len(concepts)) - math.pi / 2
        r = 905.0 if i % 2 else 745.0
        ang[d['id']] = a
        d['px'] = round(r * math.cos(a), 1)
        d['py'] = round(r * math.sin(a), 1)
        d['group'] = 'concept'
        d['tmx'] = round(30 * math.cos(a), 1)      # etiketi merkezden dışa taşı
        d['tmy'] = round(30 * math.sin(a), 1)

    arts = [n['data'] for n in nodes if n['data']['type'] in ('raw_article', 'reference')]
    bucket = collections.defaultdict(list)
    for d in arts:
        cs = nbr_concept.get(d['id'], [])
        key = min(cs, key=lambda c: len(nbr_concept.get(c, ()))) if cs else None
        bucket[key].append(d)

    # Kavram başına ayırt edici renk; makaleler bağlı oldukları kavramın rengini alır
    WEDGE = ['#a78bfa', '#34d399', '#f472b6', '#fbbf24', '#60a5fa', '#fb923c', '#22d3ee',
             '#4ade80', '#e879f9', '#facc15', '#38bdf8', '#f87171', '#2dd4bf', '#c084fc',
             '#a3e635', '#fca5a5', '#7dd3fc', '#fdba74']
    for i, d in enumerate(concepts):
        d['color'] = WEDGE[i % len(WEDGE)]
    for key, group in bucket.items():
        col = byid[key]['color'] if key else '#64748b'
        for d in group:
            d['color'] = col
            d['wedge'] = key or 'kavramsız'

    for key, group in bucket.items():
        group.sort(key=lambda d: (-d['degree'], d['label']))
        base = ang.get(key, -math.pi / 2 if key else math.pi / 2)
        for j, d in enumerate(group):
            spread = min(0.9, 0.16 + 0.05 * len(group))
            t = (j + 0.5) / max(1, len(group))
            a = base + (t - 0.5) * 2 * spread
            r = 700 + 190 + 62 * (j // 7) + (14 if key is None else 0)
            d['px'] = round(r * math.cos(a), 1)
            d['py'] = round(r * math.sin(a), 1)
            d['group'] = key or 'kavramsız'

    others = [n['data'] for n in nodes if 'px' in n['data'] and 'group' not in n['data']]
    for d in [n['data'] for n in nodes if 'px' not in n['data']]:
        others.append(d)
    for family in (('bulletin',), ('entity',), ('source', 'query', 'comparison', 'note')):
        grp = [d for d in others if d['type'] in family]
        for j, d in enumerate(grp):
            a = 2 * math.pi * j / max(1, len(grp))
            r = (255.0, 410.0)[j % 2] if family[0] == 'entity' else 330.0
            d['px'] = round(r * math.cos(a), 1)
            d['py'] = round(r * math.sin(a), 1)
            d['group'] = 'kurum' if family[0] == 'entity' else 'diğer'
            d['tmx'] = round(24 * math.cos(a), 1)
            d['tmy'] = round(24 * math.sin(a), 1)

    iso = [n['data'] for n in nodes if n['data']['isolated']]
    for j, d in enumerate(iso):
        d['px'] = round(-1180 - (j % 12) * 42, 1)
        d['py'] = round(1180 + (j // 12) * 42, 1)
        d['group'] = 'izole'

    hubs = sorted((n['data'] for n in nodes), key=lambda d: -d['degree'])[:5]
    stats = {
        'nodes': len(nodes), 'edges': len(edges),
        'types': dict(collections.Counter(n['data']['type'] for n in nodes)),
        'edge_kinds': dict(kind_cnt),
        'isolated': len(iso),
        'dupe_titles': sum(1 for k, v in titles.items() if v > 1),
        'dupe_nodes': sum(v for v in titles.values() if v > 1),
        'no_concept': len([n for n in nodes if n['data']['type'] in ('raw_article', 'reference') and n['data']['n_concepts'] == 0]),
        'new': sum(1 for n in nodes if n['data'].get('new')),
        'hubs': [{'label': d['label'], 'degree': d['degree']} for d in hubs],
        'generated': datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC'),
    }

    ASSETS.mkdir(exist_ok=True)
    bundle = {'nodes': nodes, 'edges': edges, 'palette': COLORS, 'labels': LABELS_TR, 'stats': stats}
    (WIKI / 'bundle2.json').write_text(json.dumps(bundle, ensure_ascii=False), encoding='utf-8')
    (ASSETS / 'bodies2.json').write_text(json.dumps(bodies, ensure_ascii=False), encoding='utf-8')
    # viz2.html artik repo'da bakimli (PR #3: kavram haritasi, zaman, kunye);
    # uretici ustune yazmasin — aksi halde yeni arayuz eski sablonla eziliyor.
    if not (WIKI / 'viz2.html').exists():
        (WIKI / 'viz2.html').write_text(VIZ2, encoding='utf-8')
    json.loads((WIKI / 'bundle2.json').read_text(encoding='utf-8'))
    print(f"bundle2.json: {stats['nodes']} düğüm, {stats['edges']} kenar "
          f"({(WIKI/'bundle2.json').stat().st_size//1024} KB) | gövde: "
          f"{(ASSETS/'bodies2.json').stat().st_size//1024} KB | izole {stats['isolated']}, "
          f"aynı başlık {stats['dupe_titles']} grup, yeni {stats['new']}")
    print("kenar türleri:", stats['edge_kinds'])


VIZ2 = r'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<title>KURATOR Wiki Haritası v2</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<script src="/cytoscape.min.js"></script>
<script>if(typeof cytoscape==='undefined'){document.write('<scr'+'ipt src="vendor/cytoscape.min.js"><\/scr'+'ipt>')}</script>
<style>
:root{--bg:#0b1120;--panel:#111c33;--line:#22314d;--tx:#e2e8f0;--dim:#8aa0bf;--acc:#60a5fa}
*{margin:0;padding:0;box-sizing:border-box}
body{font:13px/1.45 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--tx);height:100vh;display:flex;flex-direction:column;overflow:hidden}
header{background:linear-gradient(135deg,#131f3a,#0d1729);border-bottom:1px solid var(--line);padding:8px 14px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;flex-shrink:0}
header h1{font-size:15px;font-weight:600;white-space:nowrap}
#stats{font-size:11px;color:var(--dim)}
#q{background:#0d1729;border:1px solid var(--line);border-radius:6px;color:var(--tx);padding:5px 9px;font-size:12px;width:210px}
#q:focus{outline:none;border-color:var(--acc)}
.tb{display:flex;gap:5px;flex-wrap:wrap;margin-left:auto;align-items:center}
.tb button{padding:4px 9px;border-radius:5px;border:1px solid var(--line);background:#16233c;color:var(--dim);font-size:11px;cursor:pointer}
.tb button:hover{color:var(--tx);border-color:#3b4f75}
.tb button.on{background:var(--acc);border-color:var(--acc);color:#04101f;font-weight:600}
main{flex:1;position:relative;min-height:0}
#cy{position:absolute;inset:0}
#panel{position:absolute;top:10px;right:10px;width:390px;max-height:calc(100% - 20px);overflow-y:auto;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px;display:none;font-size:12.5px;box-shadow:0 10px 30px rgba(0,0,0,.5)}
#panel h2{font-size:14px;margin:2px 0 6px;line-height:1.3}
#panel .badge{display:inline-block;font-size:10px;padding:1px 7px;border-radius:9px;border:1px solid var(--line);color:var(--dim);margin:0 4px 4px 0;text-transform:uppercase;letter-spacing:.4px}
#panel .warn{background:#3b2013;border-color:#7c3f13;color:#fdba74}
#panel p{margin:7px 0}
#panel a{color:var(--acc);text-decoration:none}
#panel .body{margin:8px 0;color:#b9c8de;max-height:300px;overflow-y:auto;font-size:12px;border-left:2px solid var(--line);padding-left:9px}
#panel .body p{margin:5px 0}
#panel .body h4{margin:10px 0 4px;font-size:13px;color:#e6eefc;font-weight:600}
#panel .body h5,#panel .body h6{margin:8px 0 3px;font-size:12px;color:#cddcf0;font-weight:600}
#panel .body ul{margin:4px 0 6px;padding-left:16px}
#panel .body li{margin:1px 0}
#panel .body code{background:#1b2436;padding:1px 4px;border-radius:3px;font-size:11px}
#panel .body pre{background:#151d2b;padding:7px;border-radius:4px;overflow-x:auto;font-size:11px}
#panel .body a.wl{color:#7dd3fc;text-decoration:none;border-bottom:1px dotted #7dd3fc;cursor:pointer}
#panel .body a.wl:hover{color:#bae6fd;border-bottom-style:solid}
#panel .body a.wl.ext{color:#8aa0bf;border-bottom-color:#8aa0bf}
#panel ul{margin:5px 0 5px 4px;list-style:none}
#panel li{margin:2px 0}
#panel li a{cursor:pointer}
#panel .sec{margin-top:9px}
#panel .sec b{display:block;color:var(--dim);font-size:11px;text-transform:uppercase;letter-spacing:.4px;margin-bottom:3px}
#panel .x{float:right;cursor:pointer;color:var(--dim);font-size:16px;line-height:1}
#legend{position:absolute;left:12px;bottom:12px;background:rgba(17,28,51,.92);border:1px solid var(--line);border-radius:8px;padding:8px 11px;font-size:11px;max-width:270px}
#legend .r{display:flex;align-items:center;gap:6px;padding:1px 0;cursor:pointer}
#legend .r:hover{color:#fff}
#legend .d{width:10px;height:10px;border-radius:50%;flex-shrink:0}
#legend .n{color:var(--dim)}
#health{position:absolute;left:12px;top:12px;background:rgba(17,28,51,.92);border:1px solid var(--line);border-radius:8px;padding:8px 11px;font-size:11px;max-width:290px}
#health b{color:#fdba74}
#hint{position:absolute;left:50%;top:46%;transform:translate(-50%,-50%);color:#2f4062;font-size:13px;pointer-events:none;text-align:center;transition:opacity .6s}
#hits{position:absolute;left:50%;transform:translateX(-50%);margin-left:-260px;width:250px;background:var(--panel);border:1px solid var(--line);border-radius:6px;max-height:260px;overflow-y:auto;display:none;z-index:40}
#hits div{padding:5px 9px;cursor:pointer;font-size:12px;border-bottom:1px solid #1a2740}
#hits div:hover{background:#1b2b4a}
@media(max-width:700px){#panel{width:calc(100vw - 20px);right:10px}#legend,#health{display:none}#q{width:130px}}
</style></head>
<body>
<header>
  <h1>🕸️ KURATOR Wiki Haritası <span style="color:#475c85">v2</span></h1>
  <span id="stats">yükleniyor…</span>
  <input id="q" placeholder="ara: kavram, makale, kurum… ( / )" autocomplete="off">
  <div id="hits"></div>
  <div class="tb" id="tb"></div>
</header>
<main>
  <div id="cy"></div>
  <div id="hint">🖱️ tıkla → komşular • çift tıkla → sadece komşular • tekerlek → zoom</div>
  <div id="health"></div>
  <div id="legend"></div>
  <div id="panel"><span class="x" onclick="closePanel()">✕</span><div id="pc"></div></div>
</main>
<script>
var D=null, cy=null, bodies=null, sel=null;
var SHOW={concept:1,entity:1,raw_article:0,reference:0,bulletin:1,source:1,query:1,comparison:1,note:1};
var EDGE={concept:1,entity:1,sibling:0,related:1,body:1};
var LABELS=true, ONLY_NB=false;

function init(){
  fetch('bundle2.json').then(function(r){return r.json()}).then(function(d){
    D=d; build(); legend(); health(); buttons();
    document.getElementById('stats').textContent=d.stats.nodes+' düğüm · '+d.stats.edges+' kenar · '+d.stats.types.concept+' kavram · '+d.stats.types.raw_article+' makale';
    var m=/[#&]n=([^&]+)/.exec(location.hash); if(m) goTo(decodeURIComponent(m[1]));
  }).catch(function(e){document.getElementById('stats').textContent='hata: '+e.message});
  fetch('assets/bodies2.json').then(function(r){return r.json()}).then(function(b){bodies=b}).catch(function(){bodies={}});
}

function build(){
  cy=cytoscape({container:document.getElementById('cy'),elements:[].concat(D.nodes,D.edges),
    style:[
      {selector:'node',style:{'background-color':'data(color)','label':'data(short)','color':'#e8eefb','font-size':'9px','text-valign':'center','text-halign':'center','text-wrap':'wrap','text-max-width':'118px','text-margin-x':'data(tmx)','text-margin-y':'data(tmy)','text-outline-width':2.5,'text-outline-color':'#0b1120','width':'data(size)','height':'data(size)','border-width':1,'border-color':'#0b1120','background-opacity':.92}},
      {selector:'node[type="concept"]',style:{'shape':'round-rectangle','font-size':'11px','font-weight':'bold','text-max-width':'128px','border-width':2,'border-color':'#0b1120'}},
      {selector:'node[type="entity"]',style:{'shape':'hexagon','font-size':'9px','text-max-width':'104px'}},
      {selector:'node[type="bulletin"]',style:{'shape':'tag','font-size':'9px'}},
      {selector:'node[type="reference"]',style:{'shape':'diamond','font-size':'8px'}},
      {selector:'node[?new]',style:{'border-width':2.5,'border-color':'#f472b6','border-style':'dashed'}},
      {selector:'node[type="raw_article"]',style:{'font-size':'8px','text-max-width':'80px'}},
      {selector:'edge',style:{'width':1,'line-color':'#33456a','curve-style':'haystack','opacity':.22}},
      {selector:'edge[kind="concept"]',style:{'line-color':'#7c5cf0','opacity':.34,'width':1.1}},
      {selector:'edge[kind="entity"]',style:{'line-color':'#3b82f6','opacity':.25}},
      {selector:'edge[kind="sibling"]',style:{'line-color':'#64748b','opacity':.12}},
      {selector:'edge[kind="related"]',style:{'line-color':'#22d3ee','opacity':.4}},
      {selector:'.dim',style:{'opacity':.06,'text-opacity':0}},
      {selector:'node:selected',style:{'border-width':3,'border-color':'#fbbf24'}}
    ],
    layout:{name:'preset',positions:function(n){return{x:n.data('px'),y:n.data('py')}},fit:false},
    minZoom:.04,maxZoom:8,wheelSensitivity:.35,pixelRatio:'auto'});
  cy.on('tap','node',function(e){select(e.target)});
  cy.on('dbltap','node',function(e){e.target.select();onlyNeighbors(e.target)});
  cy.on('tap',function(e){if(e.target===cy){closePanel();cy.elements().removeClass('dim');ONLY_NB=false}});
  var lastThr=null;
  cy.on('zoom',function(){var t=cy.zoom()>0.55;if(t!==lastThr){lastThr=t;applyFilters()}fixLabels()});
  cy.ready(function(){applyFilters();fitAll();fixLabels()});
}
function fitAll(){cy.fit(cy.elements(':visible'),50)}

// zoom-telafili yazı boyutu: kavram/kurum etiketleri her zoom'da ~ekranda 9px okunur kalsın
var lastFont=0;
function fixLabels(){
  var z=cy.zoom()||1, f=Math.max(9,Math.min(34,8.5/z));
  if(Math.abs(f-lastFont)<0.4)return;
  lastFont=f;
  cy.nodes().filter(function(n){var t=n.data('type');return t!=='raw_article'&&t!=='reference'})
    .style('font-size',f.toFixed(1)+'px');
}

function buttons(){
  var t=document.getElementById('tb');
  t.innerHTML='';
  function b(txt,fn,on,title){var el=document.createElement('button');el.textContent=txt;if(on)el.className='on';if(title)el.title=title;el.onclick=function(){fn(el)};t.appendChild(el);return el}
  b('🧠 Kavram',function(e){toast('concept',e)},SHOW.concept);
  b('🏛 Kurum',function(e){toast('entity',e)},SHOW.entity);
  b('📄 Makale ('+D.stats.types.raw_article+')',function(e){toast('raw_article',e)},SHOW.raw_article);
  b('📰 Bülten',function(e){toast('bulletin',e)},SHOW.bulletin);
  b('🔗 Kaynak bağları',function(e){EDGE.sibling=EDGE.sibling?0:1;e.classList.toggle('on',!!EDGE.sibling);applyFilters()},EDGE.sibling,'yayıncı/aynı kaynak kardeş bağları (gürültülü)');
  b('🏷 Etiketler',function(e){LABELS=!LABELS;e.classList.toggle('on',LABELS);applyFilters()},LABELS);
  b('✨ Yeni ('+D.stats.new+')',function(e){focusFilter('new',e)},false,'son '+21+' günde eklenen');
  b('⧉ İzole ('+D.stats.isolated+')',function(e){focusFilter('isolated',e)},false);
  b('🗑 Filtreyi sıfırla',function(e){reset(e)});
  b('📐 Sığdır',function(e){fitAll()});
  b('🖼 PNG',function(e){png()});
}
var ONLY=null;
function toast(kind,el){ONLY=null;SHOW[kind]=SHOW[kind]?0:1;el.classList.toggle('on',!!SHOW[kind]);applyFilters()}
function focusFilter(kind,el){
  ONLY=(ONLY===kind)?null:kind;
  var btns=document.querySelectorAll('#tb button');
  if(ONLY)btns.forEach(function(b){b.classList.remove('on')});
  el.classList.toggle('on',!!ONLY);
  applyFilters();fitAll();fixLabels();document.getElementById('hint').style.opacity=0;
  }
  function reset(el){ONLY=null;SHOW={concept:1,entity:1,raw_article:0,reference:0,bulletin:1,source:1,query:1,comparison:1,note:1};EDGE.sibling=0;cy.elements().removeClass('dim');applyFilters();buttons();fitAll();fixLabels()}

function applyFilters(){
  cy.nodes().forEach(function(n){
    var d=n.data(), vis=!!SHOW[d.type];
    if(ONLY==='new')vis=!!d.new;
    if(ONLY==='isolated')vis=!!d.isolated;
    n.style('display',vis?'element':'none');
    var showLab=LABELS&&(cy.zoom()>0.55||(d.type!=='raw_article'&&d.type!=='reference'));
    n.style('text-opacity',showLab?1:0);
  });
  cy.edges().forEach(function(e){var k=e.data('kind');e.style('display',(EDGE[k]&&e.source().visible()&&e.target().visible())?'element':'none')});
}

function select(n){
  sel=n;cy.elements().removeClass('dim');
  var keep=n.closedNeighborhood(); keep.removeClass('dim');
  cy.elements().not(keep).addClass('dim');
  n.removeClass('dim');
  location.hash='n='+encodeURIComponent(n.id());
  panel(n);
}
function onlyNeighbors(n){ONLY_NB=!ONLY_NB;select(n)}
function goTo(id){var el=cy.getElementById(id);if(!el||!el.length)return;cy.animate({center:{eles:el},zoom:Math.max(cy.zoom(),1)}, {duration:350});select(el[0])}

function panel(n){
  var d=n.data(), h='';
  var lbl=(D.labels[d.type]||d.type);
  h+='<div class="badge" style="border-color:'+d.color+';color:'+d.color+'">'+esc(lbl)+'</div>';
  if(d.new)h+='<div class="badge warn">✨ yeni</div>';
  if(d.dupe)h+='<div class="badge warn">⧉ aynı başlık</div>';
  if(d.isolated)h+='<div class="badge warn">izole</div>';
  h+='<h2>'+esc(d.label)+'</h2>';
  h+='<p><span style="color:#8aa0bf">'+d.degree+' bağ · '+cy.edges('[source="'+d.id+'"],[target="'+d.id+'"]').filter(function(e){var o=(e.data("source")===d.id)?e.data("target"):e.data("source");return cy.getElementById(o).data("type")==="raw_article"}).length+' makale</span></p>';
  if(d.resource)h+='<p><a href="'+esc(d.resource)+'" target="_blank" rel="noopener">🔗 dış kaynak</a> &nbsp; <a href="/'+esc(d.id)+'.md" target="_blank" rel="noopener">📖 kaynak dosya</a></p>';
  else h+='<p><a href="/'+esc(d.id)+'.md" target="_blank" rel="noopener">📖 kaynak dosya</a></p>';
  if(d.description)h+='<p class="desc">'+md(d.description)+'</p>';
  var b=bodies?bodies[d.id]:'';
  if(b)h+='<div class="body">'+md(b)+'</div>';
  if(d.tags&&d.tags.length)h+='<p>'+d.tags.map(function(t){return '<span class="badge">'+esc(String(t))+'</span>'}).join('')+'</p>';
  if(d.roles&&d.roles.length){var RM={gap:['🔍','Araştırma Boşluğu'],result:['📊','Bulgular'],limitation:['⚠️','Sınırlılıklar'],method:['🧩','Yöntem'],policy:['🏛','Politika Önerisi']};
    h+='<p>'+d.roles.map(function(r){var m=RM[r];return m?'<span class="badge">'+m[0]+' '+m[1]+'</span>':''}).join('')+'</p>'}
  var nb={concept:[],entity:[],raw_article:[],bulletin:[],other:[]};
  cy.edges('[source="'+d.id+'"],[target="'+d.id+'"]').forEach(function(e){
    var o=(e.data('source')===d.id)?e.data('target'):e.data('source'), on=cy.getElementById(o);
    if(!on||!on.length)return; var od=on.data();
    (nb[od.type]||nb.other).push(od);
  });
  ['concept','entity','raw_article','bulletin','other'].forEach(function(k){
    if(!nb[k].length)return;
    nb[k].sort(function(a,b){return b.degree-a.degree});
    h+='<div class="sec"><b>'+(D.labels[k]||k)+' ('+nb[k].length+')</b><ul>'+
      nb[k].slice(0,40).map(function(o){return '<li><a onclick="goTo(\''+o.id.replace(/'/g,"\\'")+'\')">'+esc(o.label)+'</a> <span class="n" style="color:#8aa0bf">'+o.degree+'</span></li>'}).join('')+'</ul>'+
      (nb[k].length>40?'<span class="n" style="color:#8aa0bf">… +'+(nb[k].length-40)+'</span>':'')+'</div>';
  });
  document.getElementById('pc').innerHTML=h;
  document.getElementById('panel').style.display='block';
}
function closePanel(){document.getElementById('panel').style.display='none';if(sel){cy.elements().removeClass('dim');sel=null}}

/* panel gövdesindeki grafik-içi bağlantılar (delege) — inline onclick'ten sağlam */
document.addEventListener('click',function(ev){
  var a=ev.target.closest&&ev.target.closest('#pc a.wl[data-go]');
  if(!a)return;
  ev.preventDefault(); ev.stopPropagation();
  var id=a.getAttribute('data-go');
  if(id)goTo(id);
});

function health(){
  var s=D.stats, h='<b>📊 veri sağlığı</b><br>';
  h+='düğüm '+s.nodes+' · kenar '+s.edges+'<br>';
  h+='izole kayıt: <b>'+s.isolated+'</b> · aynı başlık: <b>'+s.dupe_titles+'</b> grup<br>';
  h+='kavramsız makale: <b>'+s.no_concept+'</b> · son 21 gün: <b>'+s.new+'</b><br>';
  h+='<span style="color:#8aa0bf">en bağlı: '+s.hubs.map(function(x){return esc(x.label.slice(0,26))+' ('+x.degree+')'}).join(' · ')+'</span><br>';
  h+='<span style="color:#8aa0bf;font-size:10px">'+s.generated+'</span>';
  document.getElementById('health').innerHTML=h;
}
function legend(){
  var h='';
  ['concept','entity','raw_article','bulletin','reference'].forEach(function(t){
    h+='<div class="r"><div class="d" style="background:'+D.palette[t]+'"></div>'+(D.labels[t]||t)+' <span class="n">'+(D.stats.types[t]||0)+'</span></div>';
  });
  h+='<div class="r"><div class="d" style="background:transparent;border:2px dashed #f472b6"></div>son 21 gün</div>';
  document.getElementById('legend').innerHTML=h;
}
function png(){
  var uri=cy.png({full:true,scale:1.6,bg:'#0b1120'});
  var a=document.createElement('a');a.href=uri;a.download='kurator-wiki-harita.png';a.click();
}
function esc(s){var d=document.createElement('div');d.appendChild(document.createTextNode(s==null?'':String(s)));return d.innerHTML}

/* ── mini markdown renderer: panel gövdesi için ──────────────────────────
   [[concepts/x|Etiket]]  -> grafikte o düğüme atlar (yoksa .md dosyası açar)
   [metin](url)           -> yeni sekme
   ## Başlık / **kalın** / `kod` / - liste                              */
function md(s){
  if(!s)return '';
  var ex=[], i=0;
  // kod bloklarini koru
  s=String(s).replace(/```[\s\S]*?```/g,function(m){ex.push('<pre>'+esc(m.replace(/```/g,''))+'</pre>');return '\u0000'+(i++)+'\u0000'});
  s=esc(s);
  // wikilink -> graf içi bağlantı
  s=s.replace(/\[\[([^\]|]+?)(?:\|([^\]]+?))?\]\]/g,function(m,tgt,lab){
    var id=tgt.trim().replace(/\.md$/,'');
    var text=esc((lab||tgt).replace(/\.md$/,'').split('/').pop());
    var known=window.cy&&cy.getElementById(id).length>0;
    return known
      ? '<a class="wl" data-go="'+esc(id)+'" href="javascript:void(0)">'+text+'</a>'
      : '<a class="wl ext" href="/'+esc(id)+'.md" target="_blank" rel="noopener">'+text+'</a>';
  });
  // markdown link
  s=s.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g,'<a href="$2" target="_blank" rel="noopener">$1</a>');
  // basliklar
  s=s.replace(/^######\s+(.+)$/gm,'<h6>$1</h6>').replace(/^#####\s+(.+)$/gm,'<h5>$1</h5>')
     .replace(/^####\s+(.+)$/gm,'<h4>$1</h4>').replace(/^###\s+(.+)$/gm,'<h5>$1</h5>')
     .replace(/^##\s+(.+)$/gm,'<h4>$1</h4>').replace(/^#\s+(.+)$/gm,'<h4>$1</h4>');
  // kalin / italik / kod
  s=s.replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/(?<!\*)\*([^*\n]+)\*(?!\*)/g,'<i>$1</i>');
  s=s.replace(/`([^`\n]+)`/g,'<code>$1</code>');
  // listeler
  s=s.replace(/^\s*[-*]\s+(.+)$/gm,'<li>$1</li>');
  s=s.replace(/(<li>[\s\S]*?<\/li>)(?!\s*<li>)/g,'<ul>$1</ul>');
  s=s.replace(/^\s*\d+\.\s+(.+)$/gm,'<li>$1</li>');
  // paragraflar
  s=s.split(/\n{2,}/).map(function(p){
    return /^\s*<(h\d|ul|pre|li)/.test(p)?p:'<p>'+p.replace(/\n/g,' ')+'</p>';
  }).join('');
  // kod bloklarini geri koy
  s=s.replace(/\u0000(\d+)\u0000/g,function(m,n){return ex[+n]});
  return s;
}

// arama
var qi=document.getElementById('q'), hi=document.getElementById('hits');
qi.addEventListener('input',function(){
  var v=qi.value.trim().toLowerCase(); if(v.length<2){hi.style.display='none';return}
  var out=D.nodes.filter(function(n){return (n.data.label+' '+n.data.id+' '+(n.data.tags||[]).join(' ')).toLowerCase().indexOf(v)>=0}).slice(0,18);
  hi.innerHTML=out.length?out.map(function(n){return '<div onclick="pick(\''+n.data.id.replace(/'/g,"\\'")+'\')"><b>'+esc(n.data.label.slice(0,46))+'</b> <span style="color:#8aa0bf">'+esc((D.labels[n.data.type]||n.data.type))+' · '+n.data.degree+'</span></div>'}).join(''):'<div style="color:#8aa0bf">sonuç yok</div>';
  hi.style.display='block';
});
function pick(id){hi.style.display='none';qi.value='';
  if(!SHOW[cy.getElementById(id).data('type')]){var t=cy.getElementById(id).data('type');SHOW[t]=1;buttons()}
  applyFilters();goTo(id)}
document.addEventListener('keydown',function(e){
  if(e.key==='/'&&document.activeElement!==qi){e.preventDefault();qi.focus()}
  if(e.key==='Escape'){closePanel();hi.style.display='none'}
});
document.addEventListener('DOMContentLoaded',init);
</script></body></html>'''

main()
