# 3D Geometry Copilot

An intelligent AI-powered geometry assistant that combines natural language processing with computational geometry to generate, analyze, and visualize 3D shapes and solve geometric problems.

## 🚀 Features

- **Natural Language Interface**: Ask geometry questions in plain English
- **3D Shape Generation**: Create cubes, cylinders, spheres, cones, pyramids, prisms, and more
- **Computational Geometry**: Calculate areas, volumes, surface areas, and other properties
- **OBJ Export**: Generate 3D mesh files compatible with popular 3D software
- **RAG-Powered**: Uses retrieval-augmented generation with comprehensive geometry knowledge
- **Hybrid Architecture**: Combines multiple AI agents for routing, planning, computation, and synthesis
- **Interactive REPL**: Command-line interface for real-time geometry exploration

## 📐 Supported Shapes

### Basic Solids
- **Cube**: Side length specification
- **Cuboid**: Length, width, height parameters
- **Cylinder**: Radius and height
- **Sphere**: Radius specification
- **Cone**: Base radius and height

### Complex Shapes
- **Square Pyramid**: Base side and height
- **Triangular Prism**: Triangle sides and prism height
- **Regular Hexagonal Prism**: Side length and height
- **Torus**: Major and minor radii

### Calculations
- Area calculations for 2D shapes (triangles, rectangles, circles, polygons)
- Volume and surface area for 3D solids
- Heron's formula for triangles
- Regular polygon area formulas
- Solids of revolution (torus calculations)

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- Ollama (for local LLM runtime)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/3d-geometry-copilot.git
   cd 3d-geometry-copilot
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Ollama**
   Follow instructions at [https://ollama.ai/](https://ollama.ai/) to install Ollama locally.

## 🎯 Usage

### Interactive Mode

Start the geometry assistant in interactive mode:

```bash
python run_agent_geometry.py
```

Example interactions:
```
> Create a cube with side length 5
> What is the volume of a cylinder with radius 3 and height 10?
> Generate a sphere with radius 4
> Calculate the surface area of a cone with radius 2 and height 6
```

### Single Query Mode

Run a single query and exit:

```bash
python run_agent_geometry.py --once "Create a cylinder with radius 2 and height 5"
```

The agent will:
1. Parse your natural language request
2. Retrieve relevant geometry knowledge
3. Plan the computation
4. Calculate the required properties
5. Generate 3D mesh data
6. Export OBJ file (saved as `last_output.obj`)

### Output Format

The agent returns structured JSON with:
- `shape`: The identified geometric shape
- `parameters`: Input parameters used
- `computed`: Calculated properties (volume, surface area, etc.)
- `obj`: OBJ file content (when applicable)
- `retrieved`: Relevant knowledge base entries

## 📁 Project Structure

```
3d-geometry-copilot/
├── agent/                 # Core AI agent implementation
│   ├── graph_hybrid.py   # Main hybrid agent orchestrator
│   ├── dspy_signatures.py  # DSPy AI agent signatures
│   ├── shape_registry.py   # Shape mesh generation registry
│   ├── rag/              # Retrieval-augmented generation
│   └── tools/            # Geometry computation tools
├── docs/                 # Geometry knowledge base
│   ├── geometry_definitions.md  # Formulas and definitions
│   ├── shape_library.md         # Shape specifications
│   └── output_format.md         # Output format documentation
├── static/               # Static assets and 3D models
├── run_agent_geometry.py  # Main CLI interface
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🧠 Architecture

The system uses a hybrid multi-agent architecture:

1. **Router**: Classifies the type of geometry request
2. **Retriever**: Fetches relevant geometry knowledge from the knowledge base
3. **Planner**: Creates a computational plan for the request
4. **Calculator**: Performs geometric calculations using NumPy/SciPy
5. **Synthesizer**: Combines results into a structured response

## 📚 Knowledge Base

The `docs/` directory contains comprehensive geometry knowledge:
- **geometry_definitions.md**: Area, volume, and surface area formulas
- **shape_library.md**: Shape specifications and parameter requirements
- **output_format.md**: Response format documentation

## 🔧 Development

### Adding New Shapes

1. Add shape definition to `docs/shape_library.md`
2. Implement mesh generation in `agent/shape_registry.py`
3. Add calculations to `agent/tools/geometry_tool.py`

### Extending Knowledge Base

Add new geometry formulas or definitions to the markdown files in `docs/`. The retriever automatically indexes all text files for RAG.

## 📄 License

This project is open source. See the LICENSE file for details.

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## 📞 Support

For questions or issues, please open an issue on GitHub.

---

**Built with**: Python, NumPy, SciPy, DSPy, Ollama, and modern AI techniques
