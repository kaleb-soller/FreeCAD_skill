"""Open a FreeCAD file and export all visible solids. Usage: freecadcmd export_model.py <in.FCStd> <out.step>"""
import sys
import FreeCAD as App
import Part


def main(src: str, dst: str) -> None:
    doc = App.openDocument(src)
    doc.recompute()
    objs = [o for o in doc.Objects if hasattr(o, "Shape") and o.Shape.Solids and not o.InList]
    Part.export(objs, dst)


if __name__ == "__main__":
    main(sys.argv[-2], sys.argv[-1])
