# Download
<!-- source: https://wiki.freecad.org/Download | version: 26.3 | category: User_Documentation -->

## Current stable version

The 26.3 release of FreeCAD was published on 2026-12-03. To find out what's new, see the release notes.

You can find SHA256 checksums to verify the integrity of your download on the 26.3 release page.

Previous versions can be downloaded from the releases page.

| Install instructions 64-bit installer 64-bit portable version (.7z) | Install instructions ARM (M-series) disk image Intel disk image | Install instructions x86_64 AppImage aarch64 AppImage |

### Notes for Windows users

- The following Windows versions are supported: 64-bit 10/11.
- The package can also be installed from the Chocolatey manager.

### Notes for macOS users

- MacOS 12 Monterey is the minimum supported version.

### Notes for GNU/Linux users

Most distributions carry FreeCAD in their official repositories, however, if the distribution doesn't follow a rolling release model the version they provide might be outdated. Instead you can download the AppImage above, mark it as executable and launch it without installation.

Please see the Installing on Linux page for more installation options, including daily packages for Ubuntu and derivatives.

A portable version that doesn't need installation can be achieved by starting FreeCAD with these commands:

```
cd path/to/directory_containing_AppImage/
chmod +x ./name_of_AppImage_file.AppImage
HOME="$PWD/Settings" FREECAD_USER_HOME="$PWD/Settings" ./name_of_AppImage_file.AppImage

```

More information about FreeCAD's environment variables can be found on the configuration page.

## Development versions

FreeCAD's development is active.

- For development builds and development source code, see the weekly build releases. Weekly builds are available for Linux, MacOS, and Windows there. For Linux, daily builds are also available: use the snap package's edge channel or the FreeCAD daily PPA (the latter only for Debian-based distributions).
- To compile the latest source code, see compiling.

## Additional modules and macros

The FreeCAD community provides many additional modules and macros. They can be easily installed from within FreeCAD using the Addon manager.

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
