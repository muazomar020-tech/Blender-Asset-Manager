# Blender Asset Manager

A local Blender 4.3 add-on for preparing selected objects and their materials for reuse. Version 0.1.0 uses searchable tags, not catalog folders. No external dependencies.

## Install

Run `python build.py` or use the supplied BlenderAssetManager.zip. In Blender, open Edit → Preferences → Add-ons → menu at top right → Install from Disk. Choose the intact add-on ZIP and enable Blender Asset Manager.

## Try it

1. Open a copy of a .blend file. In Object Mode select a mesh and a light.
2. Hover over the viewport, press N and choose Assets → Prepare Assets.
3. Enter a project tag such as Studio. Choose whether to include materials and request missing native previews. Confirm.
4. Switch an editor to Asset Browser → Current File. Search for Studio, Models, Lighting or Materials. Wait for preview rendering before saving. Blender may show a generic icon for some types. Disable previews on large batches if necessary.
5. For reuse across projects, save the .blend in a dedicated folder. Add that folder once in Preferences → File Paths → Asset Libraries. Keep external textures available or pack resources before moving files.

Meshes, curves, surfaces, fonts and metaballs get Models. Lights get Lighting. Assigned materials are processed once per run, including those on otherwise unsupported selections. Linked and overridden data are skipped. Existing tags and populated previews are retained. The tool does not crawl directories, import external formats or save automatically.

## Development

Run from the repository root with Blender on PATH.

    blender -b --factory-startup --python-exit-code 1 -P tests/smoke.py

The smoke test checks registration, repeated processing, camera exclusion and persistence after reopening. Preview rendering is separate from this test.

Licensed under GPL-3.0-or-later. See LICENSE.
