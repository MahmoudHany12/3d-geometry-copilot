from typing import Dict, Any, Optional
from .dspy_signatures import Router, Planner, Calculator, Synthesizer
from .rag.retrieval import Retriever
from .tools import geometry_tool as geom
from .shape_registry import generate_mesh


class HybridAgent:
    def __init__(self, docs: Dict[str, str]):
        self.router = Router()
        self.retriever = Retriever(docs)
        self.planner = Planner()
        self.calculator = Calculator(geom)
        self.synthesizer = Synthesizer()
        self.geom = geom

    def handle(self, text: str, export_obj: bool = True) -> Dict[str, Any]:
        """Process a text request: route, retrieve, plan, compute, synthesize.

        Returns a dictionary with the synthesized spec.
        """
        route = self.router.route(text)
        retrieved = self.retriever.retrieve(text, k=3)
        plan = self.planner.parse(text)
        computed = self.calculator.compute(plan)
        mesh: Optional[tuple] = None
        obj_str = ""
        shape = plan.get("shape")

        # Use registry generator for any recognized shape name (gives wide coverage)
        try:
            verts, faces = generate_mesh(shape, plan.get("params", {}))
            verts = geom.round_floats_in_array(verts, ndigits=6)
            mesh = (verts, faces)
            if export_obj:
                obj_str = geom.to_obj_string(verts, faces)
        except Exception:
            # fallback to legacy primitives
            if shape == "cylinder":
                r = plan["params"].get("radius")
                h = plan["params"].get("height")
                if r is not None and h is not None:
                    verts, faces = geom.mesh_cylinder(r, h, radial_segments=48)
                    verts = geom.round_floats_in_array(verts, ndigits=6)
                    mesh = (verts, faces)
                    if export_obj:
                        obj_str = geom.to_obj_string(verts, faces)

            elif shape == "cube":
                s = plan["params"].get("side_length")
                if s is not None:
                    verts, faces = geom.mesh_cube(s)
                    verts = geom.round_floats_in_array(verts, ndigits=6)
                    mesh = (verts, faces)
                    if export_obj:
                        obj_str = geom.to_obj_string(verts, faces)

        spec = self.synthesizer.synth(plan, computed, mesh)
        # include retrieval and optional OBJ string for convenience
        spec["retrieved"] = retrieved
        if export_obj:
            spec["obj"] = obj_str
        spec["route"] = route
        return spec
