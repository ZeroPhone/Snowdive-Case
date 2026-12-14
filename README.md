# Snowdive shell files

FreeCAD-designed 3D printable shell source files for Snowdive boards, both standalone and palmtop configuration.

## Get STLs for printing:

On Linux, you can use the handy export script to output STL files for all top-level models:

```
freecad export.py
```

Or, for Flatpak systems:

```
flatpak run org.freecad.FreeCAD export.py
```

If you'd like to modify the files beforehand (say, you need a thicker lid for your SBC, or a different display cutout), you can open the file,
make any modifications you desire, save it, close it, then run the ``export.py`` script as shown above.

Files:

* `top_pizero`: shell for Pi Zero-based Snowdive boards and the associated palmtop
