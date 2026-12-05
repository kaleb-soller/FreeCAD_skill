# Manual:Creating renderings
<!-- source: https://wiki.freecad.org/Manual%3ACreating_renderings | version: 26.3 | category: User_Documentation -->

Creating FEM analyses A gentle introduction Manual start

Rendering is the process of creating highly realistic images from 3D models by simulating lighting, materials, and textures. It’s commonly used in industries like film, video games, and product design, where photorealistic visualizations are necessary to showcase designs or concepts. While rendering can create images that closely resemble real-life photographs, it requires specialized tools to control things like lighting, reflections, and shadows.

FreeCAD, however, is focused primarily on technical modeling rather than artistic or visual effects. Its primary purpose is to create accurate 3D models for engineering, design, and manufacturing. As a result, FreeCAD does not feature advanced built-in rendering tools for photorealism.

However, FreeCAD does offer the Render workbench, which can be installed as an add-on (it’s not one of the default workbenches). This workbench allows users to connect FreeCAD models with external rendering engines like Blender Cycles, LuxCoreRender, or POV-Ray. Through the Render Workbench, users can use their models and leverage these powerful external tools to render their designs with realistic lighting and textures. This approach keeps FreeCAD lightweight and focused while still providing the flexibility for photorealistic rendering when needed.

The Render Workbench in FreeCAD integrates with several external renderers, including LuxCorerender, POV-Ray, and Blender Cycles. LuxCoreRender is a modern, physically-based renderer that delivers photorealistic images, but it requires significant computational power, especially for large scenes. POV-Ray, while older, remains a reliable raytracing engine and is less resource-intensive, though it lacks the realism of newer technologies. Blender Cycles, accessible through FreeCAD when Blender is installed, offers a powerful rendering solution with GPU and CPU support, producing high-quality images efficiently. However, it requires installing Blender separately and exporting models to Blender for rendering. Each renderer offers strengths depending on the user's balance of realism, performance, and system capabilities. Every option has its strengths and weaknesses, depending on the type of image one wants to render. The best way to know is to look at examples on each engine's website.

### Installation

Before using the Render Workbench in FreeCAD, you'll need to install both the workbench itself (as shown in this section and one of the external rendering applications such as LuxCoreRender, POV-Ray, or Blender Cycles (with Blender installed). Installing these applications is typically straightforward, as they provide installers for various platforms and are often included in software repositories on Linux distributions. Once these tools are installed, you'll be able to connect FreeCAD to these renderers to produce high-quality images.

Once POV-Ray or LuxCorerender is installed, we need to set the path to their main executable in the FreeCAD preferences. This is usually only required on Windows and Mac. On Linux, FreeCAD will pick it from the standard locations. The location of the povray or luxrender executables can be found by searching your system for files named povray (or povray.exe on Windows) and luxrender (or luxrender.exe on Windows). In the **Preferences** tab you can designate the path as well as set up some parameters.

### Rendering with PovRay

We will use the table we have been modelling in the traditional modeling chapter to produce renderings with PovRay.

- Start by loading the table.FCStd file that we modelled earlier or from the link at the bottom of this chapter and entering the workbench.
- Create a rendering project by pressing the button in the toolbar corresponding to your renderer. For our example, we will choose the  povray renderer.
- Select a template suitable for your project. We will be going with the **povray_sunlight.pov** one.
- You can also try other templates after you create a new project, simply by editing its **Template** property.
- A new project has now been created:

- You can add the desired objects to the project by selecting them and pressing on the rendering view option.

- If we wish we can apply a material to our bodies by pressing on the Material option. For our case, we will choose the matte option.
- We can now press on the  button and our rendered result will appear in a separate window.

Truth be told, the end result is not very impressive. The rendering process is iterative and takes time and patience to achieve high-quality outcomes. Additionally, as mentioned above, POV-Ray is somewhat limited in terms of realism. Feel free to experiment with different renderers. The procedure remains largely the same, with the only difference being the selection of a different renderer at the start of the process.

**Downloads**

- The table model: https://github.com/yorikvanhavre/FreeCAD-manual/blob/master/files/table.FCStd
- The file produced during this exercise: https://github.com/yorikvanhavre/FreeCAD-manual/blob/master/files/render.FCStd

**Read more**

- Blender
- POV-Ray

Creating FEM analyses A gentle introduction Manual start Raytracing

- **Tools:** New PovRay project, New LuxRender project, Insert part, Reset camera, Export project, Render

- **Utilities:** Export view to povray, Export camera to povray, Export part to povray

---

- **Additional:** Preferences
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
