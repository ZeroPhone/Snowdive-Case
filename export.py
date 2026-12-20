#!/usr/bin/env python3
# thanks to https://gist.github.com/hyOzd/2e75a9816cfabeb5b4aa

import os, sys
try:
    import FreeCAD
except ModuleNotFoundError as e:
    print("Please don't run the export script standalone!")
    print("It needs to be run from inside FreeCAD, either as:")
    print("")
    print("$ freecad export.py")
    print("")
    print("or as:")
    print("")
    print("$ flatpak run org.freecad.FreeCAD export.py")
    exit(2)
import Part

print("")
print("Starting Snowdive case part export script")
print("Please give FreeCAD some time to think...")
print("")

FreeCAD.loadFile("top_pizero.FCStd")

doc = FreeCAD.activeDocument()
base_filename = os.path.splitext(doc.FileName)[0]

objs = []

for o in FreeCAD.ActiveDocument.Objects:
    #if o.Visibility and len(o.InList) == 0: # visible, and top-level
    if len(o.InList) == 0: # top-level
         # filtering out objects before they get processed
        if not hasattr(o, "Type"):
            if "mockup" not in o.Label:
                if not o.Label.startswith("Sketch"):
                    # print(f"Exporting {o.Label}") # commented out cause it's mostly just confusing
                    objs.append(o)
                    continue
        # didn't `continue`
        pass
        # commented out to shorten output more
        #print(f"Ignoring {o.Label}") # mostly for imported objects like PCB v1 and v2

# Currently no compound models are needed - this might change in the future
#compound_objs = {'':"Lid"}
compound_objs = {}

name_trims = [
  "Stand base",
  "Bottom hinges",
  "Bottom flat-battery cover",
  "Top back cover",
  "Top back port cover",
  "Top front cover",
  "Bottom keyboard lid",
]

for obj in objs:
    # first export all non-compound so that the simplest stuff always succeeds
    if obj.Label not in compound_objs:
        label = obj.Label
        if any(label.startswith(trim) for trim in name_trims):
            for trim in name_trims:
                if label.startswith(trim):
                    label = trim; continue
        filename = base_filename + ":" + label + ".stl"
        obj.Shape.exportStl(filename)
        print(f"Exported {filename}")

for obj in objs:
    # now we only work on compound objects
    if obj.Label not in compound_objs:
        continue
    filename = base_filename + ":" + obj.Label + ".stl"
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
