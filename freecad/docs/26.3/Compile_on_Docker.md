# Compile on Docker
<!-- source: https://wiki.freecad.org/Compile_on_Docker | version: 26.3 | category: User_Documentation -->

Compile on macOS FreeCAD Docker CLI mode Index This page is for archival purposes only, see the relevant section of the Developers Handbook for up-to-date information.

## Overview

Among the options for building and installing FreeCAD, there is the option of using Docker. This method is primarily useful for FreeCAD developers, using Linux or macOS computers.

### Benefits

All of FreeCAD's dependencies are already installed, compatible with each other, and configured appropriately, allowing you to get started developing very quickly.

- The dependencies are contained within the docker container, preventing any unwanted packages contaminating your workstation, and preventing any clashing versions.
- The source code and build directories are outside the docker container. This allows you to use your preferred editors, versioning systems, dev tools etc, without having to set them up in the docker container. You can just use them as normal, right from your workstation. (Also, it means you don't have to rebuild the docker container each time you want to build FreeCAD.)
- For those using obscure *nix distros and instructions are not available for fetching dependencies, all you need to install on your workstation is docker, which is quite commonly available across many distributions.
- It provides a static, immutable development environment. I personally find this useful when developing to reduce the number of potential variables that could be causing an issue. You know you've not altered something esoteric in the environment between builds. For developers collaborating, and both using the same docker container, you can be sure you're both working from the same environment, which reduces communication errors caused by differences in environment.

## Docker Repository

- Original: https://gitlab.com/daviddaish/freecad_docker_env
- Official: https://GitHub.com/FreeCAD/Docker

## Prerequisites

- 10GB of free storage
- Docker

## Installation

### Download the source

The best way to get FreeCAD's source code is to clone the Git repository. For this you need the `git` program which can be easily installed in most Linux and macOS distributions, and it can also be obtained from the official website.

This will place a copy of the latest version of the FreeCAD source code in a new directory called `freecad_source`.

```
git clone --recurse-submodules https://github.com/FreeCAD/FreeCAD.git ~/my_code/freecad_source

```

For more information on using Git, and contributing code to the project, see Source code management.

### Create build directory

Create a directory to hold your compiled FreeCAD source.

```
mkdir ~/my_code/freecad_build

```

### Pull Docker image

Pull the Docker image. (Official image coming soon.)

```
docker pull registry.gitlab.com/daviddaish/freecad_docker_env:latest

```

### Allow access to your window manager

In order for FreeCAD to launch it's GUI from within the Docker container, you need to give Docker access permissions to your window manager. In most Linux distributions, this is the X window system. You can use the below command to allow blanket access to X, until you reboot or logoff your computer.

```
xhost +

```

If you're connected to any untrusted systems, such as via `ssh`, this will make you vulnerable to malicious code. Either close any `ssh` connections, or look into more secure xhost permissions, which is outside the scope of this tutorial.

#### MacOS users

For those using macOS, the X window system may not be installed. The XQuartz project is a long running open source project that will allow you to add it to your computer. You can find it here.

### Launch the docker image

Assign environment variables so the Docker container will mount FreeCAD's source code, and build directory. In addition, you can mount an extra directory to contain any files you'd like to use for testing purposes. In the below snippet, we've left it as your home directory as a simple default.

```
fc_source=~/my_code/freecad_source
fc_build=~/my_code/freecad_build
other_files=~/

```

Launch the Docker image.

```
docker run -it --rm \
-v $fc_source:/mnt/source \
-v $fc_build:/mnt/build \
-v $other_files:/mnt/files \
-e "DISPLAY" -e "QT_X11_NO_MITSHM=1" -v /tmp/.X11-unix:/tmp/.X11-unix:ro \
registry.gitlab.com/daviddaish/freecad_docker_env:latest

```

### Build FreeCAD

You can build FreeCAD using the installed build script, or using your preferred method.

```
/root/build_script.sh

```

### Run FreeCAD

Once FreeCAD has been built, it can be run as normal.

```
/mnt/build/bin/FreeCAD

```

You can find the attached directories in the `/mnt` directory.

## Discussion

- Docker env build container
- VSCode setup with Docker (1)
- VSCode setup with Docker (2)

## Related

- AppImage

Compile on macOS FreeCAD Docker CLI mode Index User documentation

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
