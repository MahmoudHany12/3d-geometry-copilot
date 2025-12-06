"""Canonical DSPy-like signatures for the agent.

This module is a clean, minimal implementation used by the `HybridAgent`.
"""
from typing import Dict, Any, Optional
import re
from . import shape_registry


class Router:
    def route(self, text: str) -> str:
        t = text.lower()
        if any(k in t for k in ["generate", "mesh", "obj", "3d", "shape"]):
            return "generate_3d"
        if any(k in t for k in ["area", "volume", "compute", "how many"]):
            return "compute"
        return "describe"


class Planner:
    def parse(self, text: str) -> Dict[str, Any]:
        out: Dict[str, Any] = {"shape": None, "params": {}}
        t = text.lower()
        # try to detect any registered shape keywords first
        for name in shape_registry.REGISTRY.keys():
            if name in t:
                out["shape"] = name
                break
        # legacy fallbacks
        if out["shape"] is None:
            if "cylinder" in t:
                out["shape"] = "cylinder"
            if "cube" in t:
                out["shape"] = "cube"
        # extract explicit named parameters if present (e.g. "radius 2", "height:3")
        def find_named(name: str) -> Optional[float]:
            m = re.search(rf"{name}\s*[:=]?\s*([0-9]+\.?[0-9]*)", t)
            if m:
                try:
                    return float(m.group(1))
                except Exception:
                    return None
            return None

        nums = re.findall(r"([0-9]+\.?[0-9]*)", text)
        vals = [float(x) for x in nums]

        # sensible defaults
        defaults = {
            "cylinder": {"radius": 1.0, "height": 1.0},
            "cube": {"side_length": 1.0},
        }

        if out["shape"] == "cylinder":
            # prefer named params
            r = find_named("radius") or find_named("r")
            h = find_named("height") or find_named("h")
            if r is None and len(vals) >= 1:
                r = vals[0]
            if h is None and len(vals) >= 2:
                h = vals[1]
            # interpret adjectives
            if r is None and "small" in t:
                r = 0.5
            if h is None and "short" in t:
                h = 0.5
            # fall back to defaults
            out["params"]["radius"] = r if r is not None else defaults["cylinder"]["radius"]
            out["params"]["height"] = h if h is not None else defaults["cylinder"]["height"]

        if out["shape"] == "cube":
            s = find_named("side") or find_named("side_length") or find_named("size")
            if s is None and len(vals) >= 1:
                s = vals[0]
            if s is None and "small" in t:
                s = 0.5
            out["params"]["side_length"] = s if s is not None else defaults["cube"]["side_length"]
        return out


class Calculator:
    def __init__(self, geom_tool: Any):
        self.geom = geom_tool

    def compute(self, plan: Dict[str, Any]) -> Dict[str, Any]:
        shape = plan.get("shape")
        p = plan.get("params", {})
        if shape == "cylinder":
            r = p.get("radius")
            h = p.get("height")
            if r is None or h is None:
                return {}
            vol = self.geom.volume_cylinder(r, h)
            sa = self.geom.surface_area_cylinder(r, h)
            return {"volume": vol, "surface_area": sa}
        if shape == "cube":
            s = p.get("side_length")
            if s is None:
                return {}
            vol = self.geom.volume_cube(s)
            sa = self.geom.surface_area_cube(s)
            return {"volume": vol, "surface_area": sa}
        return {}


class Synthesizer:
    def synth(
        self,
        plan: Dict[str, Any],
        computed: Dict[str, Any],
        mesh: Optional[tuple] = None,
    ) -> Dict[str, Any]:
        spec = {
            "shape": plan.get("shape"),
            "parameters": plan.get("params", {}),
            "computed": computed,
            "mesh": {
                "vertices": mesh[0].tolist() if mesh is not None else [],
                "faces": mesh[1] if mesh is not None else [],
            },
        }
        return spec