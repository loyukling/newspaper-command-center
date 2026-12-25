import datetime as dt, re, json, html, subprocess, pathlib, concurrent.futures
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo
P=pathlib.Path
now=dt.datetime.now(ZoneInfo('Asia/Singapore'))
feeds=['https://feeds.bbci.co.uk/news/world/rss.xml','https://feeds.bloomberg.com/markets/news.rss','https://economictimes.indiatimes.com/rssfeedstopstories.cms','https://www.zaobao.com.sg/','https://www.zaobao.com.sg/publication/xin-ming-ri-bao']
def parse(i,raw):
 if i<3:
  for n in ET.fromstring(raw).findall('.//item'):
   url=n.findtext('link','').strip()
   if not re.match(r"https://(?:[a-z0-9-]+[.])*(?:bbc[.]co[.]uk|bbc[.]com|bloomberg[.]com|economictimes[.]indiatimes[.]com)/",url): continue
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
   if t and (now.date()-dt.datetime.strptime(d,'%Y%m%d').date()).days in range(7):
    items[u]=dict(t=t,u=u,d=d,i=i)
  if not items: raise ValueError('No recent headlines')
  return sorted(items.values(),key=lambda x:x['d'],reverse=True)[:10]
 except Exception as e:
  print('::warning::',feeds[i],e)
  return []
with concurrent.futures.ThreadPoolExecutor(5) as ex: groups=list(ex.map(load,range(5)))
print(now,[len(g) for g in groups])
if not any(groups): raise SystemExit('Keeping the previous deployment')
data=dict(stamp=now.strftime('%Y-%m-%d %H:%M'),groups=groups)
P('public').mkdir(exist_ok=True)
P('public/index.html').write_text(P('template.html').read_text().replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')))
