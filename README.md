# LLM-Driven Parametric CAD Generation Prototype

## Overview
This prototype demonstrates a minimal pipeline for converting natural language descriptions into parametric CAD models using CadQuery. It focuses on a simple, rule-based approach for text-to-CAD, covering two basic part types:
- Hollow cylindrical spacer
- Rectangular base plate with corner holes

## Approach
- Input: English prompt describing a part
- Output: CadQuery Python script that generates the part
- Pipeline: Prompt → Rule-based parser → CadQuery code

## Assumptions
- Only two part types are supported for MVP (see above)
- Prompts must follow the example format (see below)
- No LLM or online API is required for the MVP
- CadQuery is installed via pip (see requirements.txt)

## How to Run
1. Install requirements:
   ```powershell
   pip install -r requirements.txt
   ```
2. Run the prototype with a prompt:
   ```powershell
   python main.py "Create a hollow cylindrical spacer with outer diameter 40 mm, inner diameter 20 mm, and height 15 mm."
   ```
   This writes a CadQuery script to `output.py`.
3. (Optional) Run the generated script in CadQuery GUI or export to STL as needed.

## Example Inputs and Outputs
See `examples/` for sample prompts and generated scripts.

### Example 1
**Prompt:**
Create a hollow cylindrical spacer with outer diameter 40 mm, inner diameter 20 mm, and height 15 mm.

**Output:**
See `examples/output1.py`

### Example 2
**Prompt:**
Create a rectangular base plate of length 80 mm, width 40 mm, and thickness 8 mm with four corner holes of diameter 5 mm.

**Output:**
See `examples/output2.py`

### Example 3 (unsupported prompt)
**Prompt:**
Create a cone with base diameter 30 mm and height 50 mm.

**Output:**
Unrecognized prompt. Supported: cylindrical spacer, rectangular base plate.

## What Works
- Converts supported prompts to valid CadQuery scripts
- Easy to extend for more shapes or LLM integration

## Limitations
- Only two part types supported
- Prompts must match expected format
- No geometry validation or rendering included

## Next Steps (with more time)
- Add LLM or NLP model for more flexible parsing
- Support more shapes and features
- Add geometry validation and 3D rendering
- Support for point cloud input (Option B)
