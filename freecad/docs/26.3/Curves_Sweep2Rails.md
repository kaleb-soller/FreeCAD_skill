# Curves Sweep2Rails
<!-- source: https://wiki.freecad.org/Curves_Sweep2Rails | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. MapOnFace ProfileSupport Curves

| Curves Sweep2Rails |
| Menu location |
|---|
| Surfaces → Sweep2Rails |
| Workbenches |
|---|
| Curves |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **Curves Sweep2Rails** tool creates a sweep either with a ruled surface and a list of profile edges or with two rails and at least two profiles.

## Usage

1. Do one of the following:

  - Select a ruled surface and then select a list of profile edges.
  - Select 2 rails and at least 2 profiles.

2. There are several ways to invoke the tool:

  - Press the Sweep2Rails button.
  - Select the **Surfaces →  Sweep2Rails** option from the menu.

3. A **Sweep_2_rails** object is created.

## Properties

See also: Property View.

A **Sweep_2_rails** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Birail** (`Link`): Birail object.
- Data**Blending** (`Enumeration`): Blending method.

  - `Average`: ...
  - `Blend` (default): ...
  - ` Rail1`: ...
  - ` Rail2`: ...

- Data**Extend** (`Bool`): Extend to rail limits.
- Data**Parametrization** (`Float`): Parametrization of interpolating curves.
- Data**Points** (`VectorList`): Points.
- Data**ProfileSamples** (`Integer`): Profile Samples.
- Data**Profiles** (`LinkList`): List of profiles.
- Data**RailSamples** (`Integer`): Profile Samples.

MapOnFace ProfileSupport Curves Curves

- Curves IsoCurve, Curves JoinCurve, Curves ParametricComb, Curves ParametricSolid, .................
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
