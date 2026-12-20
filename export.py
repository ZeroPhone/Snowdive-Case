#!/usr/bin/env python3
# thanks to https://gist.github.com/hyOzd/2e75a9816cfabeb5b4aa

print("Starting script")

import os, sys
import FreeCAD
import Part

FreeCAD.loadFile("top_pizero.FCStd")

doc = FreeCAD.activeDocument()
base_filename = os.path.splitext(doc.FileName)[0]

objs = []

for o in FreeCAD.ActiveDocument.Objects:
    #if o.Visibility and len(o.InList) == 0: # visible, and top-level
    if len(o.InList) == 0: # top-level
        if not hasattr(o, "Type"):
            print(f"Exporting {o.Label}"); objs.append(o)
        else:
            print(f"Ignoring {o.Label}") # mostly for imported objects like PCB v1 and v2

# Currently no compound models are needed - this might change in the future
#compound_objs = {'':"Lid"}
compound_objs = {}

for obj in objs:
    # first export all non-compound so that the simplest stuff always succeeds
    if obj.Label not in compound_objs:
        if obj.Label.startswith("Sketch"):
            continue
        if "mockup" in obj.Label:
            continue
        filename = base_filename + "_" + obj.Label + ".stl"
        obj.Shape.exportStl(filename)
        print(f"Exported {filename}")

for obj in objs:
    # now we only work on compound objects
    if obj.Label not in compound_objs:
        continue
    filename = base_filename + "_" + obj.Label + ".stl"
    add_obj_name_start = compound_objs[obj.Label]
    add_obj = None
    for other_obj in objs:
        if other_obj.Label != obj.Label and other_obj.Label.startswith(add_obj_name_start):
            add_obj = other_obj; break
    if add_obj is None:
        print("Cannot find pair object for {obj.Label} ({add_obj_name_start})")
        import sys; sys.exit(1)
    fuse = obj.Shape.fuse(add_obj.Shape)

    ooobj = doc.addObject("Part::Feature", f"{obj.Label}+{add_obj.Label}")
    ooobj.Shape = fuse
    doc.recompute()
    ooobj.Shape.exportStl(filename)
    print(f"Exported {filename}")

sys.exit(0)
