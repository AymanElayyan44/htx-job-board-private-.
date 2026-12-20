import json, sys, datetime
src, out = sys.argv[1], sys.argv[2]
rows=[]
for line in open(src, encoding='utf-8'):
    line=line.strip()
    if not line: continue
    o=json.loads(line)
    d=dict(o.get('data',{})); d['id']=o.get('id'); d['version']=o.get('version'); d['updatedAt']=o.get('updatedAt')
    for k in ('files',): d.pop(k,None)   # photo blob ids are board-internal
    rows.append(d)
order=["Intake","Estimate","Supplement","Parts","Repair","Total Loss","Awaiting Pickup","Released"]
rows.sort(key=lambda r:(order.index(r.get('status')) if r.get('status') in order else 99, r.get('date') or '9'))
doc={"exported_at":datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat(timespec='seconds'),
     "source":"HTX Shop WIP Board — https://claude.ai/artifact/M6atqTAvTft5vTgpGfx18r (collection vehicles)",
     "count":len(rows),"open":sum(1 for r in rows if r.get('status')!='Released'),
     "open_balance":round(sum(float(r.get('bal') or 0) for r in rows if r.get('status')!='Released'),2),
     "vehicles":rows}
json.dump(doc,open(out,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
print(doc['count'],doc['open'],doc['open_balance'])
