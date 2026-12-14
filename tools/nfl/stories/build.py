"""Integrate the NFL Stories shelf in a V17 generated dashboard without touching any prediction bytes."""
from pathlib import Path
import json, hashlib, re, os, base64, gzip, argparse, datetime as dt, tempfile
from zoneinfo import ZoneInfo
from publish import publish
from portable import portable

HERE=Path(__file__).resolve().parent
PT=ZoneInfo('America/Los_Angeles')
def sha(data):return hashlib.sha256(data).hexdigest()
def read(p):return p.read_text(encoding='utf8')
def file(name):return read(HERE/name)
def dump(o):return json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c').replace('\u2028',r'\u2028').replace('\u2029',r'\u2029')
def verify(ok,msg):
    if not ok:raise ValueError(msg)
def one(s,old,new):
    verify(s.count(old)==1,'NFL template changed near '+old[:60])
    return s.replace(old,new)
def template(site):
    raw=read(site/'nfl17-offline.js')
    return gzip.decompress(base64.b64decode(raw.split('"')[1],validate=True)).decode('utf8')
def insert(s,book,stamp,version):
    # Preserve updated forecast code between named hooks and fail if a hook disappears.
    if '/*BEGIN JANUS STORIES*/' not in s:
        s=one(s,'</head>','<style id="stories-style">/*BEGIN JANUS STYLE*//*END JANUS STYLE*/</style></head>')
        s=one(s,"desk:'Game desk',records:","desk:'Game desk',stories:'Stories',records:")
        s=one(s,"desk:'Match center',records:","desk:'Match center',stories:'Stories',records:")
        s=one(s,"const q=Object.fromEntries(new URLSearchParams(location.hash.slice(1)));Object.assign(s,initial());","const q=Object.fromEntries(new URLSearchParams(location.hash.slice(1)));storyParse(q);Object.assign(s,initial());")
        s=one(s,"if(o.tab==='latest')return url250();","if(o.tab==='stories')return patch.tab?(s.tab==='stories'&&storyState.t?storyTrail.index||storyIndex():storyIndex()):storyUrl();if(o.tab==='desk'&&s.tab==='stories'&&storyTrail.desk&&!patch.game)return storyTrail.desk;if(o.tab==='latest')return url250();")
        s=one(s,"+teamHistoryShortcut(p,i,t)+","+storyShortcut(p,i,t)+")
        s=one(s,"+scoreLeader(p)+'</section>';","+scoreLeader(p)+'</section>'+storyRelated(i);")
        s=one(s,"$('page').innerHTML='<div class=\"pagehead\">","$('page').innerHTML=s.tab==='stories'?storyPage():'<div class=\"pagehead\">")
        s=one(s,"+titles[s.tab]+'</h1><p class=\"sub\">","+titles[s.tab]+'</h1>'+storyWeekLink(s.tab)+'<p class=\"sub\">")
        s=one(s,"try{history.replaceState(null,'',url())}catch{}\n tick();","storyAfter();try{history.replaceState(s.tab==='stories'?{janusStories:{...storyTrail}}:null,'',url())}catch{}\n tick();")
        s=one(s,"e.preventDefault();const {act:k,val:v}=el.dataset;","const {act:k,val:v}=el.dataset;if(k==='tab'&&(v==='stories'||s.tab==='stories'))return;e.preventDefault();")
        s=one(s,'<option value="768">Tablet','<option value="430">Large phone · 430 px</option><option value="768">Tablet')
        s=one(s,'[320,390,768,1440]','[320,390,430,768,1440]')
        start=s.index("if(!window.offlineTemplate){$('download')")
        end=s.index("if(window.top===window.self&&$('phone'))",start)
        s=s[:start]+'/*BEGIN JANUS STORIES*//*END JANUS STORIES*/\n'+s[end:]
    def block(label,text,s):
        start='/*BEGIN JANUS '+label+'*/';end='/*END JANUS '+label+'*/'
        verify(s.count(start)==s.count(end)==1,'Missing story hook')
        return s.split(start,1)[0]+start+'\n'+text+'\n'+end+s.split(end,1)[1]
    font='/* '+file('OFL.txt').replace('*/','')+' */\n'+file('fonts.css')
    s=block('STYLE',font+'\n'+file('stories.css'),s)
    source='const storyBook='+dump(book)+';\nconst storyStyle='+dump(json.loads(file('art.json')))+';\n'
    s=block('STORIES',source+file('stories.js')+'\n'+file('portable.js'),s)
    for name,val in [('nfl-generated-utc',stamp),('nfl-display-version',version),('nfl-display-utc',stamp)]:
        s,n=re.subn('(<meta name="'+name+'" content=")[^"]+(">)',lambda z:z[1]+val+z[2],s)
        verify(n==1,name)
    s,n=re.subn(r"const uiBuild='[^']+';","const uiBuild='"+stamp+"';",s)
    verify(n==1 and s.count('##CHUNKS##')==1,'Invalid export')
    return s
def build(site,add=None,stamp=None,check_links=False,source=None):
    site=site.resolve()
    base=json.loads(read(site/'manifest.json'))
    verify(base['sport']=='NFL','NFL only')
    saved={k:sha((site/k).read_bytes()) for k in ['nfl17-0.js','nfl17-1.js','nfl17-marks.js']}
    verify(all(base['files'][k]==v for k,v in saved.items()),'Forecast data mismatch')
    old=template(site)
    verify(base['data_sha256'] in old,'Unmatched template')
    stamp=stamp or dt.datetime.now(dt.timezone.utc).replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%SZ')
    pt=dt.datetime.strptime(stamp,'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=dt.timezone.utc).astimezone(PT)
    version=stamp[:10].replace('-','')+'-nfl-stories-'+stamp[11:19].replace(':','')
    book=json.loads(json.dumps(publish(site,add=add,check_links=check_links)))
    previous=base.get('stories',{})
    dates=previous.get('published_dates_pt',{}).copy()
    for t in book['stories']:
        date=dates.setdefault(t['slug'],pt.date().isoformat())
        verify(t['edition_date_pt']<=date<=pt.date().isoformat(),'Invalid edition date')
        t['published_date_pt']=date
    verify(set(dates)=={t['slug']for t in book['stories']},'Removed old story')
    out=insert(old,book,stamp,version)
    index,companion,offline=portable(out,site,book)
    changed={'index.html':index,'Janus-NFL-V17.html':companion,'nfl17-offline.js':offline}
    files={str(p.relative_to(site)):p.read_bytes() for p in sorted((site/'stories').rglob('*')) if p.is_file()}
    allowed={'stories/catalog.json','stories/OFL.txt'}
    for t in book['stories']:
        if 'cover' in t:allowed.add('stories/'+t['cover'])
        for e in t['editions']:
            for c in e['cards']:allowed.update(['stories/'+c['path'],'stories/'+c['thumb']])
    verify(set(files)==allowed,'Unexpected files in story collection')
    count=len(book['stories']);eds=[e for t in book['stories'] for e in t['editions']]
    cards=sum(len(e['cards'])for e in eds)
    meta=dict(catalog='stories/catalog.json',published_dates_pt=dates,prepared_utc=stamp,
              stories=count,editions=len(eds),graphics=cards,clubs=sorted(set(k for t in book['stories'] for k in t['teams'])),
              games=[t['fixture']for t in book['stories'] if t['fixture']],new_forecasts=0,new_grades=0)
    if source:meta['previous_git_revision']=source
    if base['display_revision']!=version:base['previous_display']=base['display_revision']
    base.update(display_revision=version,generated_utc=stamp,ui_prepared_utc=stamp,
        generated_pacific=pt.isoformat(),ui_prepared_pacific=pt.isoformat(),offline_sha256=sha(companion),stories=meta)
    status=('## Stories\n\n[Read Stories](https://nfl.janusforecast.com/#tab=stories) · [Publishing guide](../../../tools/nfl/stories/PUBLISHING.md) · [Catalog](stories/catalog.json)\n\n'
            +str(count)+' stories, '+str(len(eds))+' editions and '+str(cards)+' graphics. This editorial edition was prepared on '+stamp[:10]+'. It made no changes to forecasts or grades. The original edition dates and market observations are separate from publication. Use Offline in the live header to download the full single-file collection with the original PNGs. The static companion includes compact copies for local reading.\n\n')
    intro,tail=read(site/'README.md').split('\n',1)
    tail=re.sub(r'<!-- STORIES START -->.*?<!-- STORIES END -->\n','',tail,flags=re.S)
    changed['README.md']=(intro+'\n<!-- STORIES START -->\n'+status+'<!-- STORIES END -->\n'+tail).encode()
    for name,b in {**changed,**files}.items():
        if name in base['files']:base['files'][name]=sha(b)
        if name not in base['files'] or name in base['supplements']:base['supplements'][name]=sha(b)
        base['bytes'][name]=len(b)
    changed['manifest.json']=(json.dumps(base,ensure_ascii=False,indent=2)+'\n').encode()
    with tempfile.TemporaryDirectory(dir=site) as tmp:
        for name,b in changed.items():(Path(tmp)/name).write_bytes(b)
        for name in changed:os.replace(Path(tmp)/name,site/name)
    print(version, count,'stories',len(eds),'editions',cards,'graphics',sha(changed['manifest.json']))
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--site',type=Path,default=HERE.parents[2]/'docs/nfl/v17')
    cli.add_argument('--add',type=Path)
    cli.add_argument('--stamp')
    cli.add_argument('--source')
    cli.add_argument('--check-links',action='store_true')
    a=cli.parse_args()
    build(a.site,a.add,a.stamp,a.check_links,a.source)
