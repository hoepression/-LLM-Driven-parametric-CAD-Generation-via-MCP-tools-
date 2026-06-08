"""
cad_generator.py - Converts text prompt to CadQuery code and extracts parameters

This module contains a slim rule-based parser for the MVP and a helper to
generate CadQuery code. It also exposes `parse_prompt` which returns a
parameter dictionary that we use for lightweight 2D rendering without
CadQuery installed.
"""

import re
from typing import Dict, Optional


def parse_prompt(prompt: str) -> Optional[Dict]:
    """Parse a supported prompt and return a dict describing the part.

    Supported types:
      - hollow cylindrical spacer: expects outer diameter, inner diameter, height
      - rectangular base plate with corner holes: expects length, width,
        thickness, hole diameter

    Returns None for unsupported prompts.
    """
    p = prompt.lower()
    if "cylindrical spacer" in p:
        od_m = re.search(r"outer diameter (\d+)", p)
        id_m = re.search(r"inner diameter (\d+)", p)
        h_m = re.search(r"height (\d+)", p)
        if not (od_m and id_m and h_m):
            return None
        return {
            "type": "cylindrical_spacer",
            "outer_diameter_mm": float(od_m.group(1)),
            "inner_diameter_mm": float(id_m.group(1)),
            "height_mm": float(h_m.group(1)),
        }
    if "rectangular base plate" in p:
        l_m = re.search(r"length (\d+)", p)
        w_m = re.search(r"width (\d+)", p)
        t_m = re.search(r"thickness (\d+)", p)
        hd_m = re.search(r"holes? of diameter (\d+)", p)
        if not (l_m and w_m and t_m and hd_m):
            return None
        return {
            "type": "rectangular_plate",
            "length_mm": float(l_m.group(1)),
            "width_mm": float(w_m.group(1)),
            "thickness_mm": float(t_m.group(1)),
            "hole_diameter_mm": float(hd_m.group(1)),
        }
    return None


def prompt_to_cadquery(prompt: str) -> str:
    """Generate a simple CadQuery script for supported prompts.

    This returns a string containing Python code that uses CadQuery.
    """
    params = parse_prompt(prompt)
    if not params:
        return "# Unrecognized prompt. Supported: cylindrical spacer, rectangular base plate."

    if params["type"] == "cylindrical_spacer":
        od = params["outer_diameter_mm"]
        id_ = params["inner_diameter_mm"]
        h = params["height_mm"]
        return f"""import cadquery as cq
result = cq.Workplane('XY').circle({od/2}).circle({id_/2}).extrude({h})
show_object(result)
"""

    if params["type"] == "rectangular_plate":
        l = params["length_mm"]
        w = params["width_mm"]
        t = params["thickness_mm"]
        hd = params["hole_diameter_mm"]
        code = f"""import cadquery as cq
result = cq.Workplane('XY').box({l}, {w}, {t})
# Four corner holes
for x in [{-l/2 + hd/2}, {l/2 - hd/2}]:
    for y in [{-w/2 + hd/2}, {w/2 - hd/2}]:
        result = result.faces('>Z').workplane().pushPoints([(x, y)]).hole({hd})
show_object(result)
"""
        return code

    return "# Unrecognized prompt."
