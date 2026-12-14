"""Update the academic publication cache using OpenAlex and optional Scholar CSV.
No scraping; no third-party packages. API failure leaves last valid cache untouched.
"""
import csv, json, os, re, time, unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / '_data'
ORCID = '0000-0002-1800-7919'
KEY = os.environ.get('OPENALEX_API_KEY', '').strip()
BASE = 'https://api.openalex.org'

def api(path, **params):
    if KEY:
        params['api_key'] = KEY
    url = BASE + path + '?' + urlencode(params)
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers={'User-Agent': 'ABD-Academic-Site/1.0', 'Accept': 'application/json'}), timeout=35) as response:
                return json.load(response)
        except HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise RuntimeError(f'OpenAlex HTTP {exc.code}; existing cache retained.') from None
        except (OSError, ValueError):
            if attempt == 2:
                raise RuntimeError('OpenAlex request failed; existing cache retained.') from None
        time.sleep(2 ** (attempt + 1))

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', str(s or '')).casefold() if c.isalnum())

def doi(s):
    s = str(s or '').strip()
    s = re.sub(r'^https?://(?:dx\.)?doi\.org/|^doi:\s*', '', s, flags=re.I)
    return s.lower() if s.startswith('10.') and '/' in s else ''

def safe_url(s):
    s = str(s or '').strip()
    try:
        u = urlsplit(s)
        return s if u.scheme == 'https' and u.netloc and not u.username and not u.password else ''
    except ValueError:
        return ''

def year(s):
    m = re.fullmatch(r'\d{4}', str(s or '').strip())
    return int(m.group()) if m else None

def classify(w):
    t = w.get('type') or ''
    crossref = w.get('type_crossref') or ''
    src = ((w.get('primary_location') or {}).get('source') or {}).get('type')
    if crossref == 'proceedings-article' or t == 'proceedings-article' or src == 'conference': return 'Conference paper'
    if t == 'preprint' or crossref == 'posted-content': return 'Preprint'
    if t == 'dataset': return 'Dataset'
    if t in ('dissertation','thesis'): return 'Thesis'
    if t in ('book','book-chapter'): return 'Book / chapter'
    if t in ('article','review') and (src == 'journal' or crossref in ('journal-article','review')): return 'Journal article'
    return 'Other'

def from_work(w):
    loc = w.get('primary_location') or {}
    source = loc.get('source') or {}
    d = doi(w.get('doi'))
    oa = w.get('best_oa_location') or {}
    return {'title': w.get('display_name') or w.get('title') or '',
            'authors': ', '.join(a.get('author', {}).get('display_name') or a.get('raw_author_name') or '' for a in w.get('authorships', []) if a.get('author') or a.get('raw_author_name')),
            'year': year(w.get('publication_year')), 'type': classify(w),
            'venue': source.get('display_name') or '', 'doi': d,
            'url': 'https://doi.org/'+d if d else safe_url(loc.get('landing_page_url')) or safe_url(w.get('id')),
            'pdf': safe_url(oa.get('pdf_url')), 'openalex_id': safe_url(w.get('id')),
            'citations': w.get('cited_by_count'), 'sources': ['OpenAlex']}

def scholar_rows(path):
    if not path.exists(): return []
    result = []
    with path.open(encoding='utf-8-sig', newline='') as f:
        for raw in csv.DictReader(f):
            r = {k.strip().lower(): (v or '').strip() for k,v in raw.items() if k and isinstance(v,str)}
            title = r.get('title','')
            if not title: continue
            d = doi(r.get('doi'))
            result.append({'title':title,'authors':r.get('authors') or r.get('author',''), 'year':year(r.get('year') or r.get('publication year')), 'venue':r.get('publication') or r.get('journal') or r.get('conference') or '', 'type':'Other','doi':d,'url': 'https://doi.org/'+d if d else safe_url(r.get('url')), 'pdf':'','citations':None,'sources':['Google Scholar CSV']})
    return result

def merge(rows):
    result=[]
    for row in rows:
        if not row.get('title'): continue
        d=doi(row.get('doi')); n=norm(row['title'])
        match=next((x for x in result if (d and doi(x.get('doi'))==d) or (norm(x['title'])==n and not (d and doi(x.get('doi')) and d!=doi(x.get('doi'))))),None)
        if match is None:
            result.append(dict(row)); continue
        match['sources']=sorted(set(match.get('sources',[])+row.get('sources',[])))
        for k in ('title','authors','year','venue','doi','url','pdf','openalex_id'):
            if row.get(k) and (not match.get(k) or ('OpenAlex' in row.get('sources',[]) and k in ('doi','pdf','openalex_id'))): match[k]=row[k]
        if match.get('type') in (None,'Other') and row.get('type'): match['type']=row['type']
        if 'OpenAlex' in row.get('sources',[]) and row.get('citations') is not None:
            match['citations']=row['citations']
    return sorted(result,key=lambda x:(-(x.get('year') or 0),x['title'].casefold()))

def main():
    seed=json.loads((DATA/'publication_seed.json').read_text(encoding='utf-8'))
    scholar=scholar_rows(DATA/'google_scholar.csv')
    author=api('/authors/orcid:'+ORCID)
    if ORCID not in str(author.get('orcid','')) and ORCID not in str(author.get('observed_orcids',[])):
        raise RuntimeError('ORCID identity check failed; cache unchanged.')
    name=norm(author.get('display_name'))
    if 'dawood' not in name or 'bakar' not in name:
        raise RuntimeError('Unexpected author name; cache unchanged.')
    aid=author['id'].rsplit('/',1)[-1]
    if not re.fullmatch(r'A\d+',aid): raise RuntimeError('Invalid author identifier.')
    works=[]; cursor='*'; seen=set()
    while cursor:
        if cursor in seen: raise RuntimeError('Pagination loop; cache unchanged.')
        seen.add(cursor)
        page=api('/works',filter='author.id:'+aid,per_page=100,cursor=cursor,select='id,doi,display_name,publication_year,type,type_crossref,authorships,primary_location,best_oa_location,cited_by_count')
        works.extend(page['results']); cursor=page.get('meta',{}).get('next_cursor')
        if not page['results']: break
        if len(seen)>30: raise RuntimeError('Unexpected publication volume; cache unchanged.')
    if not works: raise RuntimeError('OpenAlex returned no works; cache unchanged.')
    rows=merge(seed+scholar+[from_work(w) for w in works])
    stats=author.get('summary_stats') or {}
    counts=sorted([{'year':x['year'],'count':x['cited_by_count']} for x in author.get('counts_by_year',[]) if isinstance(x.get('year'),int) and isinstance(x.get('cited_by_count'),int)],key=lambda x:x['year'])
    output={'updated_at':datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),'author_url':author['id'],'metrics':{'citations':author.get('cited_by_count'),'h_index':stats.get('h_index'),'i10_index':stats.get('i10_index')},'annual':counts,'annual_max':max([x['count'] for x in counts]+[1]),'scholar_import_count':len(scholar),'works':rows}
    target=DATA/'publications_cache.json'; temp=target.with_suffix('.tmp'); temp.write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); temp.replace(target)
    print(f'Updated {len(rows)} bibliography entries ({len(works)} OpenAlex records, {len(scholar)} Scholar CSV rows).')

if __name__=='__main__': main()
