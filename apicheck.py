#!/usr/bin/env python3
import argparse,json,sys,time,urllib.request,urllib.error
def evaluate(status,ms,is_json,headers):
    score=100;issues=[]
    if status is None or status>=500:score-=50;issues.append("Endpoint down or server error")
    elif status>=400:score-=25;issues.append("Client error response")
    if ms>2000:score-=20;issues.append("Slow response >2s")
    elif ms>800:score-=10;issues.append("Response slower than 800ms")
    if not is_json:score-=10;issues.append("Response is not valid JSON")
    h={k.lower() for k in headers}
    if "access-control-allow-origin" not in h:issues.append("No CORS header")
    return {"score":max(0,score),"issues":issues}
def check(url):
    if "://" not in url:url="https://"+url
    start=time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={"Accept":"application/json","User-Agent":"APIHealthChecker/1.0"}),timeout=15) as r:
            body=r.read(500000);status,headers=r.status,dict(r.headers)
    except urllib.error.HTTPError as e:body,status,headers=e.read(),e.code,dict(e.headers or {})
    ms=round((time.time()-start)*1000)
    try:json.loads(body);is_json=True
    except Exception:is_json=False
    return {"url":url,"status":status,"response_ms":ms,"json":is_json,**evaluate(status,ms,is_json,headers)}
def main():
    a=argparse.ArgumentParser();a.add_argument("url");x=a.parse_args();print(json.dumps(check(x.url),indent=2));return 0
if __name__=="__main__":sys.exit(main())
