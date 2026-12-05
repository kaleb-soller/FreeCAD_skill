# Git buildpackage
<!-- source: https://wiki.freecad.org/Git_buildpackage | version: 26.3 | category: User_Documentation -->

Modern Debian development workflows involve packaging with Git and the primary tool for doing that is git-buildpackage. git-buildpackage provides a `gbp` command with several options similar to the `git` command itself. Many of these commands are themselves just a wrapper of lower-level Debian tools, so the complexity to learning packaging can be quite high.

To get around that, here are the short & simple steps to getting started with git-buildpackage. This should work on nearly any Debian-based distribution, but I recommend working on this in a clean and separate environment a Debian Unstable virtual machine.

1. Install it with `sudo apt install git-buildpackage`
2. Grab the dotfiles at the end of this page. You'll need: `~/.gbp.conf`, `~/.pbuilderrc`, and `~/.quiltrc`
3. The package build will occur in a clean environment. Create it with `sudo git-pbuilder create`
4. Find the URL of a package you want to build on https://salsa.debian.org, the Debian project's self-hosted GitLab instance
5. Create a clone of it with `gbp clone --all <URL>`
6. Enter the cloned repo's directory with `cd`
7. Run the build with `gbp buildpackage -us -uc`
8. When it's finished, your packages will be at `../build-area/`.

##### gbp.conf

Location: `~/.gbp.conf`

https://gitlab.com/kkremitzki/dotfiles/blob/master/.gbp.conf

##### pbuilderrc

Location: `~/.pbuilderrc`

https://gitlab.com/kkremitzki/dotfiles/blob/master/.pbuilderrc

##### quiltrc

Location: `~/.quiltrc`

https://gitlab.com/kkremitzki/dotfiles/blob/master/.quiltrc User documentation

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
