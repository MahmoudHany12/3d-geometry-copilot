from run_agent_server import app
from fastapi.testclient import TestClient

with TestClient(app) as client:
    r = client.get('/')
    print('GET / ->', r.status_code)
    print('HTML head starts:', r.text[:120])
    # Try a query too
    resp = client.post('/query', json={'query':'Create a cube', 'export_obj': False})
    print('POST /query ->', resp.status_code)
    print(resp.json())
