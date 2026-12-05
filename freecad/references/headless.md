# Headless Usage

- Run: `freecadcmd script.py` (Windows: `FreeCADCmd.exe`)
- Export STEP: `Part.export([obj], "out.step")`
- Export STL: `import Mesh; Mesh.export([obj], "out.stl")`
- No GUI modules (`FreeCADGui`) in headless mode.
