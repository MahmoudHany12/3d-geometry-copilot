#!/usr/bin/env python3
"""Interactive CLI to run the geometry HybridAgent.

Features:
- Loads text docs from the `docs/` directory and uses them as retrieval corpus.
- Starts an interactive REPL where the user types natural-language requests.
- Supports a `--once` CLI flag to run a single query and exit (useful for demos).
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict

from agent.graph_hybrid import HybridAgent


def load_docs(path: str) -> Dict[str, str]:
    """Read all text files under `path` and return a mapping name->content."""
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
            # ignore unreadable files
            continue
    return docs


def run_once(agent: HybridAgent, query: str) -> None:
    res = agent.handle(query, export_obj=True)
    print(json.dumps(res, indent=2))
    # optionally write OBJ to disk if present
    if res.get("obj"):
        out = "last_output.obj"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(res["obj"])
        print(f"OBJ written to: {out}")


def repl(agent: HybridAgent) -> None:
    print("Geometry Agent REPL — type 'exit' to quit")
    while True:
        try:
            text = input("> ")
        except (KeyboardInterrupt, EOFError):
            print("\nbye")
            return
        if not text:
            continue
        if text.strip().lower() in ("exit", "quit"):
            print("bye")
            return
        res = agent.handle(text, export_obj=True)
        # concise summary
        shape = res.get("shape")
        params = res.get("parameters")
        computed = res.get("computed")
        print(json.dumps({"shape": shape, "parameters": params, "computed": computed}, indent=2))
        if res.get("obj"):
            print("(OBJ available; written to last_output.obj)")
            with open("last_output.obj", "w", encoding="utf-8") as fh:
                fh.write(res["obj"])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--docs", default="docs", help="Path to docs directory")
    parser.add_argument("--once", required=False, help="Run a single query and exit")
    args = parser.parse_args()

    docs = load_docs(args.docs)
    agent = HybridAgent(docs)

    if args.once:
        run_once(agent, args.once)
    else:
        repl(agent)


if __name__ == "__main__":
    main()
