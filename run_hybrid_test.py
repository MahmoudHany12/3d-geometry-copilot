import json
from agent.graph_hybrid import HybridAgent

agent = HybridAgent({"doc1": "example"})
res = agent.handle("Create a cylinder with radius 1 and height 2", export_obj=False)
print(json.dumps(res, indent=2))
