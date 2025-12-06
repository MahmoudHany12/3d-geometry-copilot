"""Simple FastAPI server exposing the geometry HybridAgent.

Endpoints:
- GET /health -> basic health check
- POST /query -> JSON {"query":str, "export_obj":bool, "obj_path":Optional[str]} returns the synthesized spec

Run with: `uvicorn run_agent_server:app --reload --port 8000` (requires FastAPI + uvicorn installed).
"""
from typing import Dict, Optional
import os

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from agent.graph_hybrid import HybridAgent


class QueryRequest(BaseModel):
    query: str
    export_obj: bool = True
    obj_path: Optional[str] = None


app = FastAPI(title="Geometry Agent API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve the static UI (if present) at the application root
if os.path.isdir("static"):
    # mount under /static so it doesn't shadow API routes
    app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def root_index():
    # serve the single-page app
    index_path = os.path.join("static", "index.html")
    if os.path.isfile(index_path):
        return FileResponse(index_path)
    return {"status": "no ui available"}


def load_docs(path: str) -> Dict[str, str]:
    docs: Dict[str, str] = {}
    if not os.path.isdir(path):
        return docs
    for fname in os.listdir(path):
        full = os.path.join(path, fname)
        if not os.path.isfile(full):
            continue
        try:
            with open(full, "r", encoding="utf-8") as fh:
                docs[fname] = fh.read()
        except Exception:
            continue
    return docs


@app.on_event("startup")
def startup() -> None:
    docs = load_docs("docs")
    # attach agent to app.state for reuse
    app.state.agent = HybridAgent(docs)


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/query")
def query(req: QueryRequest):
    agent: HybridAgent = app.state.agent
    res = agent.handle(req.query, export_obj=req.export_obj)
    # optionally write OBJ to disk if requested
    obj_path = req.obj_path or ("last_output.obj" if req.export_obj else None)
    if req.export_obj and res.get("obj") and obj_path:
        try:
            with open(obj_path, "w", encoding="utf-8") as fh:
                fh.write(res["obj"])
            res["obj_path"] = obj_path
        except Exception:
            res["obj_path"] = None
    return res
