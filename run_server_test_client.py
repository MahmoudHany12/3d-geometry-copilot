from run_agent_server import app
from fastapi.testclient import TestClient

with TestClient(app) as client:
	resp = client.post(
		"/query",
		json={"query": "Create a cylinder with radius 0.25 and height 0.6", "export_obj": False},
	)
	print(resp.status_code)
	print(resp.json())
