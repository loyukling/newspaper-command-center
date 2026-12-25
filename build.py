import datetime as dt, re, json, html, subprocess, pathlib, concurrent.futures
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo
P=pathlib.Path
now=dt.datetime.now(ZoneInfo('Asia/Singapore'))
feeds=['https://feeds.bbci.co.uk/news/world/rss.xml','https://www.zaobao.com.sg/','https://time.com/feed/','https://www.nationalgeographic.com/','https://feeds.feedburner.com/TheHackersNews','https://blogs.cisco.com/networking/feed','https://blogs.cisco.com/security/feed']
def parse(i,raw):
 if i==3:
  from urllib.parse import urljoin, urlsplit
  for link,body in re.findall(r'<a\b[^>]*?\shref=["\x27]([^"\x27]+)["\x27][^>]*>(.*?)</a>',raw.decode(),re.S|re.I):
   url=urljoin(feeds[i],html.unescape(link))
   parts=urlsplit(url)
   if parts.scheme!='https' or parts.netloc!=urlsplit(feeds[i]).netloc: continue
   title=' '.join(html.unescape(re.sub('<[^>]*>',' ',body)).split())
   if '/article/' not in parts.path or len(title)<15: continue
   yield title,url,''
 elif i!=1:
  for n in ET.fromstring(raw).findall('.//item'):
   url=n.findtext('link','').strip()
   if not re.match(r"https://(?:[a-z0-9-]+[.])*(?:bbc[.]co[.]uk|bbc[.]com|time[.]com|thehackernews[.]com|blogs[.]cisco[.]com)/",url): continue
   if i>=5 and not url.startswith('https://blogs.cisco.com/'): continue
   try: date=parsedate_to_datetime(n.findtext('pubDate')).astimezone(now.tzinfo).strftime('%Y%m%d')
   except Exception: continue
   yield html.unescape(n.findtext('title','')).strip(),url,date
 else:
  for path,date,body in re.findall(r'<a\b[^>]*?\shref="(/[\w/-]+/story(\d{8})-\d+)[^"]*"[^>]*>(.*?)</a>',raw.decode(),re.S):
   h=re.search(r'<h[1-5][^>]*>(.*?)</h',body,re.S)
   if h: yield html.unescape(re.sub('<[^>]*>','',h[1])).strip(),'https://www.zaobao.com.sg'+path,date
def load(i):
 try:
  raw=subprocess.check_output(['curl','-fsSL','--compressed','--max-time','35','--retry','2',feeds[i]])
  items={}
  for t,u,d in parse(i,raw):
   if t and (not d or (now.date()-dt.datetime.strptime(d,'%Y%m%d').date()).days in range(90 if i>=5 else 7)):
    items.setdefault(u,dict(t=t,u=u,d=d,i=min(i,5)))
  if not items: raise ValueError('No recent headlines')
  return sorted(items.values(),key=lambda x:x['d'],reverse=True)[:10]
 except Exception as e:
  print('::warning::',feeds[i],e)
  return []
with concurrent.futures.ThreadPoolExecutor(len(feeds)) as ex: groups=list(ex.map(load,range(len(feeds))))
# Combine both professional development topics into one source, favouring five of each.
networking, security = groups[5:]
unique = {}
for story in networking[:5]+security[:5]+networking[5:]+security[5:]:
 unique.setdefault(story['u'],story)
groups[5:] = [sorted(list(unique.values())[:10], key=lambda x:x['d'], reverse=True)]
print(now,[len(g) for g in groups])
if not any(groups): raise SystemExit('Keeping the previous deployment')
data=dict(stamp=now.strftime('%Y-%m-%d %H:%M'),groups=groups)
P('public').mkdir(exist_ok=True)
P('public/wallpaper.webp').write_bytes(P('wallpaper.webp').read_bytes())
P('public/index.html').write_text(P('template.html').read_text().replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')))

