---
title: "Opening and editing USD scenes in the browser"
date: 2026-12-29
slug: "webusd"
description: "A USD viewer and editor that runs entirely in the browser: the real OpenUSD compiled to WebAssembly, with layers, editing, undo and a Python console. No installs and no uploads"
tags: ["app", "usd", "three.js", "wasm"]
ShowToc: false
---

I work with [USD](https://openusd.org/) files very often, and have for many years. It has always been a bit of a hassle to get set up with it because to open and visualize a scene on a new machine you need to either build it locally or download binaries from somewhere (like [NVidia](https://developer.nvidia.com/openusd)) and then launch `usdview` via the commandline. You can't even install `usdview` from `pip` or a package manager very easily either.

So I vibe-coded **[WebUSD](https://1danielcoelho.github.io/WebUSD/)**, which is a simple and (hopefully) intuitive web-browser-based viewer _and editor_ for USD files. It looks like this:

[![A scene open in WebUSD, with its layers, prims and properties next to the 3D view](screenshot.jpg)](screenshot.jpg)

## Main features
- Nothing is ever uploaded anywhere: this is a set of pure javascript / WebAssembly blobs that I'm serving directly from GitHub pages. There is no backend;
- (On Chrome and Edge) it can open files directly from disk, perform edits, and can save the same files back to disk, overwriting them like any desktop app would. On Firefox and other browsers you can open the whole folder and download the changed files back out though (in a .zip if there are many);
- 3D viewer with gizmos for manipulating objects;
- The 3D viewer can handle static and skinned meshes, plays stage animations, and handles UsdPreviewSurface materials;
- Text editor for editing the USD layers directly, and reloading them into the opened stage;
- Full console that is a Python REPL and injects handy additional objects like `prim`, `stage`, etc. to make it easy to manipulate the app via script. It can also run Python scripts directly;
- Full scene graph editor, allowing you to add/edit/remove layers, prims, properties, metadata, property metadata, references, variants. This includes some fancier options like copy/cut/paste of prims, reparenting and renaming prims, picking the edit target, creating a new variant set and editing inside variants, and even moving opinions between layers;
- There is a layer tree viewer on the left that lets you select individual layers and see and edit only the opinions in that particular layer. Selecting one layer fades out on the viewport the objects that are only authored on other layers;
- Color coding system for annotating the different layers and where every property opinion comes from. You can also click a property to see any weaker opinions below the stronger one;
- Full undo/redo support showing the complete transaction history (bottom of the app), letting you go back and forth easily;
- Options to pick the geometry purpose, material purpose and material render context to display;
- Option in "View -> Check the stage..." that uses the same rules `usdchecker` does to check the opened stage for problems;
- Option in "View -> Stage statistics..." to see overall info about the stage like the number and size of meshes and the distribution of prims;
- Option in "File -> Export flattened..." to flatten the stage to a single layer;
- Payloads load in the background while you use the app, and can be loaded and unloaded per prim;
- You can use `?url=` on the app URL to directly load a USD file from the web. Some examples:
    - Ambulance: https://1danielcoelho.github.io/WebUSD/?url=https://raw.githubusercontent.com/usd-wg/assets/main/full_assets/Vehicles/USD_Mini_Car_Kit/assets/vehicles/ambulance/asset/ambulanceFullAsset.usda
    - Minecraft blocks: https://1danielcoelho.github.io/WebUSD/?url=https://raw.githubusercontent.com/usd-wg/assets/main/full_assets/McUsd/McUsd.usda
    - OpenChessSet (Good example of the background payload loading. MaterialX materials not supported though...): https://1danielcoelho.github.io/WebUSD/?url=https://raw.githubusercontent.com/usd-wg/assets/main/full_assets/OpenChessSet/chess_set.usda
- The entire thing is a 5MB download, and only brings in additional blobs as needed (e.g. Python when opening the console);
- It can nevertheless handle very large stages, only loading what it needs;

## Some gifs

Clicking around on the layer tree view, selecting different layers:

[![Clicking on different layers to see what each one contributes to the scene](layers.gif)](layers.gif)

Translation gizmo being used:

[![Moving a crate, which writes its new position into another layer](edit.gif)](edit.gif)

This is an example of how you'd send some opinions to a different layer:

[![Moving the opinions about a ball from one layer to another](send.gif)](send.gif)

Example of running some Python commands in the REPL to create geometry, then using the undo/redo to reverse the effects of the script:

[![Running a Python script that adds a spiral of cubes, then undoing and redoing it](python.gif)](python.gif)

The [ALab](https://dpel.aswf.io/alab/) scene opens in WebUSD in about 20 seconds on my machine:

[![The ALab scene open in WebUSD](alab.jpg)](alab.jpg)
*Animal Logic ALab Copyright 2024 Animal Logic Pty Limited. All rights reserved.*

## How this is implemented
- Completely vibe-coded with Opus 5.6 in `high` effort over about two days (maybe about 3 hours total actual human time, most of which were UX/QA passes or reading and writing markdown files);
- We compile the OpenUSD library version 26.11 (with some patches) to WebAssembly, and statically link it all together;
- The Python is actual CPython 3.14 also compiled to WebAssembly, by the [Pyodide](https://pyodide.org/en/stable/) project. The Python part is a separate WASM blob, that is fetched when you first use the console. The Python WASM and a .zip with the `.py` parts (as bytecode) are an additional 7MB on top of the 5MB for the base app;

## Some caveats and quirks
- USD is all about having your scene be described by a bunch of files that it composes together. This means it's a bit awkward to make a viewer like this, as you can't just provide a single file to see your scene: You really need to provide all of your files, and you actually need to read the files to know what other files they need. To handle this, there are two paths you can take:
    - Provide a whole folder right away, at which point it will ask "hey what is the entry point USD file to open though?". Then the scene will be able to use all files in your provided folder;
    - Try opening a single file. If there are missing references, the app will tell you, at which point you can usually just pick the same folder the file is in and it will sort itself out.
- Even if you do the above however, if one of your files is referencing another USD layer _outside of the provided folder_, somewhere else in your filesystem, it won't be able to reach it. Chrome/Edge only lets us access the folder you provide. That will be shown as a broken reference in the app;
- The renderer is a simple custom one made with three.js (so not Hydra, and not `usdview` directly). It handles basic lights and shadows, and Materials are drawn as the closest thing to a UsdPreviewSurface, including the MaterialX and Arnold ones. There's no subdivision, volumes or NURBS yet;
- By being a page like this the app can only use 4 GB of memory, so the truly large scenes won't fully load. It should stop and tell you when it gets there though;
- There's no support for custom asset resolvers or custom USD plugins;
- (On Chrome and Edge) It does edit your actual files, so maybe don't try it for the first time on the only copy of something important;
- We have an approximated UDIM support that just uses the first tile over the whole mesh;
- Regular desktop applications using the USD SDK can memory-map the binary USD files for very efficient reads of only the needed parts. Here, even via Chrome/Edge we're still copying the memory of those needed parts over and not just mapping them, so the performance is likely slightly worse. Like the desktop applications, ASCII files are read whole. We have to read USDZ files whole too, while desktop applications don't;

## Here are some potential future next steps
- Full animation curve editor with keyfame editing and interpolation options (_very complex_ because of sublayers and value clips);
- Proper support for MaterialX / .mtlx files and other file format plugins like maybe GLTF or FBX files;
- Proper UDIM support;

## Conclusion
I think this turned out pretty good! It's absolutely crazy that I can just ask Claude "hey can you add a Python REPL please? thanks" or ask it to just "add a text editor real quick so we can edit the USD layers directly" and both actually work perfectly the first try.

I made this mostly for myself, but I think I'd actually reach for it instead of usdview at this point. If you also work with USD, please give it a try and let me know if something breaks or if you have any other ideas for it!

It's open source and on GitHub [here](https://github.com/1danielcoelho/WebUSD).

Cheers!
