# Output Format Contract

## 1. JSON Object Structure
{
  "shape": "<string>",
  "parameters": {
      "radius": <float>,
      "height": <float>,
      ...
  },
  "computed": {
      "volume": <float>,
      "surface_area": <float>,
      "edges": <int>,
      "vertices_count": <int>,
      "faces_count": <int>
  }

}

## 2. OBJ Format Guidelines
- Lines starting with `v` represent vertices.
- Lines starting with `f` represent faces.
- Vertex indexing starts from 1.
- Triangles or quads allowed.

Example:
v 0.0 0.0 0.0
v 1.0 0.0 0.0
v 1.0 1.0 0.0
f 1 2 3

## 3. Naming Conventions
- snake_case for parameters
- shape names lowercased
- coordinate system:
  - x (right), y (up), z (forward)
- orientation conventions:
  - cylinder axis = y-axis
  - cone tip = positive y-axis
  - sphere centered at origin

## 4. Required Output Guarantees
- All floating numbers rounded to 6 decimals
- Final output must be valid JSON
- OBJ must match mesh definitions perfectly

