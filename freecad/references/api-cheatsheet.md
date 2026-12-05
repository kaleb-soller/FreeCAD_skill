# FreeCAD API Cheatsheet

```python
import FreeCAD as App, Part
doc = App.newDocument("Model")
box = doc.addObject("Part::Box", "Box"); box.Length = box.Width = box.Height = 10
doc.recompute()
assert box.Shape.isValid()
```

TODO: Sketcher constraints, PartDesign Body/Pad/Pocket, boolean ops, fillets, assemblies.
