# Developer hub
<!-- source: https://wiki.freecad.org/Developer_hub | version: 26.3 | category: User_Documentation -->

The information on this page may be obsolete, see the Developers Handbook for up-to-date information.

---

This is the place to come if you want to contribute to the development of the FreeCAD software. Many of the following pages might be outdated. Check the official FreeCAD Developers Handbook for more up to date information: https://freecad.github.io/DevelopersHandbook/

These pages are in the early stage of development. If you can't find the information you are looking for, or have found useful information somewhere we have not linked to, then please leave a comment on the forum and someone will look into it.

## Developer Documentation

The developer documentation comprises the following sections:

### Compiling FreeCAD

- GitHub repo: If you are new to git, read Source code management
- Compiling on Windows
- Compiling on Linux
- Compiling on MacOS
- Compiling with a custom OCCT
- License details: About the FreeCAD licences and allowed uses of the source code and application.
- Logo and other assets: How the FreeCAD logo and other assets of FreeCAD should be used.
- Third Party Libraries
- Third Party Tools
- Start up and Configuration
- Source documentation
- Use GitHub issues when you have a problem or think you may have found a bug

### Packaging

Packaging consists in taking the compiled binaries and Python source files of FreeCAD, and distributing them for use in a particular system.

- Linux packaging

  - Debian development
  - Debian Unstable
  - Git buildpackage

- Windows packaging
- MacOS packaging

### Build Support Tools

- The FreeCAD Build Tool

  - Adding an application module to FreeCAD

- Debugging FreeCAD
- Testing FreeCAD
- Compiling (Speeding up) FreeCAD
- Continuous Integration

### Modifying FreeCAD

- Understanding The FreeCAD source code
- Submitting patches
- Add Features or a Workbench to FreeCAD
- Branding or *how to give FreeCAD a unique look*
- Artwork we made for FreeCAD, that you can freely reuse.
- Artwork guidelines standards for icons
- Translating FreeCAD
- Extra Python modules, or *how to extend python functionality within FreeCAD*
- Google Summer of Code get involved via Google's student support program.
- Fine-tuning shows different options and parameter switches that can overcome problems.
- Wrapping a C++ class in Python shows how to create the Python wrapper for a C++ class.
- Checklist for adding a Feature to a C++ workbench provides an aid for contributors.

- Translating an external workbench

### Module developer's guide

FreeCAD Mod Dev Guide: This is an ebook under writing on GitHub, please fork and send pull request to contribute.

Chapters:

- Overview and Software Architecture
- Source code structure
- Base and App module
- Gui module
- Python wrapping
- Modular design
- FEM module source analysis (mixed C++ and Python)
- Development of CFD Module (pure Python)
- Module testing and debugging
- Contribute code with git

Latest PDF preview can be downloaded from PDFfolder of this GitHub repository.

### Internals

#### OpenCascade Documentation

OpenCascade is a software development platform for 3D surface and solid modeling, CAD data exchange, and visualization, mostly in the form of C++ libraries.

- Roman Lygin's tutorials
- Full Online Documentation
- Reference Manual
- The openCascade wiki (currently containing ?? Chinese spam)
- Compiling with a custom OCCT

#### File format

File Format FCStd. The files created with FreeCAD are `.zip` files that include the BREP geometry, as well as XML data that describes the document.

#### Sketcher solver

- Sketcher Solver Architecture Booklet (forum thread), source in GitHub.
- PlaneGCS solver in the FreeCAD source code; important files are GCS.cpp and SubSystem.cpp.
- Recent Several Sketcher improvements.

The Sketcher solver isn't perfect, as there are some issues with numerical precision when using large values, see Adventure of fixing sketcher solver for large sketches.

The development of a new solver architecture could improve the way the solver is used both in the Sketcher Workbench, and for assembly of 3D bodies. See Reimplementing constraint solver.

## Roadmap

FreeCAD, though usable in certain areas, is at the beginning of a long way into the CAD mainstream. There is still a lot to do to reach a state where we can compete with commercial software.

FreeCAD 1.0 Development Cycle

## Community

- IRC channel ,synchronized with gitter channel
- Development forum

- Development roadmap

## Credits

Contributors

User documentation

- **Getting started**
- **Installation:** Download, Windows, Linux, Mac, Additional components, Docker, AppImage, Ubuntu Snap
- **Basics:** About FreeCAD, Interface, Mouse navigation, Selection methods, Object name, Preferences, Workbenches, Document structure, Properties, Help FreeCAD, Donate

---

- **Help:** Tutorials, Video tutorials
- **Workbenches:** Std Base, Assembly, BIM, CAM, Draft, FEM, Inspection, Material, Mesh, OpenSCAD, Part, PartDesign, Points, Reverse Engineering, Robot, Sketcher, Spreadsheet, Surface, TechDraw, Test Framework

---

- **Addons:** Addon Manager, External workbenches, Scripting and macros

---

- **Hubs:** User hub, Power users hub, Developer hub
