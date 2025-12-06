import json
from urllib import request

url = "http://127.0.0.1:8000/query"
data = json.dumps({"query":"Create a cylinder with radius 0.3 and height 0.8","export_obj":False}).encode('utf-8')
req = request.Request(url, data=data, headers={'Content-Type':'application/json'})
with request.urlopen(req, timeout=10) as resp:
    print(resp.status)
    print(resp.read().decode('utf-8'))
