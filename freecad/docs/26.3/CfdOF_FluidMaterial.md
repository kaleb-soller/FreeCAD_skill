# CfdOF FluidMaterial
<!-- source: https://wiki.freecad.org/CfdOF_FluidMaterial | version: 26.3 | category: User_Documentation -->

PhysicsModel SolverControl CfdOF

| CfdOF FluidMaterial |
| Menu location |
|---|
| CfdOF → Add fluid properties‏‎ |
| Workbenches |
|---|
| CfdOF |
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

The **CfdOF FluidMaterial** command opens a task panel to edit a Fluid Properties‏‎ object. This object holds the properties of a fluid used in a simulation. These can be entered manually, or selected from a fluid library. One Fluid Properties‏‎ object is automatically added when an Analysis container is created. In case of a multi-phase Physics Model, additional fluids can be defined by adding more Fluid Properties‏‎ objects.

## Usage

### Create additional fluid data object (multi-phase)

1. If required: activate the correct Analysis container by double-clicking it in the Tree View.
2. Ensure the Data**Phase** property of the Physics Model in the container is set to `FreeSurface`.
3. There are several ways to invoke the command:

  - Press the Add fluid properties‏‎ button.
  - Select the **CfdOF →  Add fluid properties‏‎** option from the menu.

4. A **FluidProperties** data object is added to the container.
5. The task panel opens. See Options for more information.
6. Press the OK button to confirm and finish the command.

### Edit fluid data object

1. Do one of the following:

  - Only for single phase: Follow steps 1 and 3 described above.
  - For single phase and multi-phase: Double-click a **FluidProperties** data object in the Tree View.

2. The task panel opens. See Options for more information.
3. Press the OK button to confirm and finish the command.

## Options

The options selected in the Physics Model dictate the inputs required in the Fluid Properties task panel. The image below shows the Fluid Properties task panel for an non-isothermal simulation. CfdOF Properties task panel

### Material name

The input box allows the fluid name to be entered. A fluid selected from the Predefined fluid library will automatically populate this input box, but can be overridden. The name entered will appear in the Analysis Container tree.

### Fluid properties

- Isothermal fluids

: The physical properties of an Isothermal fluid will not change during the simulation and therefore only data for a single temperature point is required.
:

- Input box **Cp**.

: Specific Heat Capacity at constant pressure.
: This is required when simulating non-isothermal, single phase fluid, under Steady State. Cp is the amount of energy required to raise the temperature of 1 kg of fluid by one degree Kelvin, in an isobaric process. As this is under Steady State, only a single data point is required at the conditions that the simulation is occurring.
:

- Input box **Density**.

: Mass per unit of volume of a material/fluid.
:

- Input box **DynamicViscosity**.

: A measure of a fluids resistance to deformation at a given rate and sometimes referred to as the absolute viscosity. The dynamic viscosity divided by the fluid's density gives the kinematic viscosity.

- Non-isothermal

:

- Optionally select **Compressible**.

: When a non-isothermal simulation is selected, in the Physics Model, the **Compressible** checkbox becomes visible. If unchecked, incompressible fluids can be simulated within a compressible solver, if the compressibility plays no significant role.
:

- Input box **Molar Mass**.

: The Molar Mass or Molecular Weight of the fluid.
:

- **Polynomials**

: Temperature-polynomials are used when simulating non-isothermal, incompressible fluids. The simulation occurs over a temperature range and the fluid property data must be determined over the range.
: The Polynomial provides a means of inputting coefficients for a temperature-polynomial, in the format:
: Temperature-polynomial = a + b × T + c × T + d × T
: where a, b, c and d are coefficients and T is Temperature. The polynomials will accept up to 8 coefficients. Enter each coefficient, separated by a space, for the temperature-polynomial, starting with the constant followed by the higher powers.
: e.g. Cp = 9850.69 -48.6714xT +0.13736T -0.000127063xT
: would be entered as:
: 9850.69 -48.6714 0.13736 -0.000127063
:
:

- Input box **CpPolynomial**.

: Temperature-polynomial for Specific Heat Capacity at constant pressure.
:
:

- Input box **DensityPolynomial**.

: Temperature-polynomial for Density.
:
:

- Input box **DynamicViscosityPolynomial**.

: Temperature-polynomial for Dynamic Viscosity.
:
:

- Input box **ThermalConductivityPolynomial**.

: Temperature-polynomial for Thermal Conductivity.
:

- **Sutherland**

: The Sutherland formula is used when simulating non-isothermal, compressible fluids. It is used for approximating the viscosity of gases, at different temperatures. It is used for single-component gases at low pressure, however can also be used for Air, as the main components of Nitrogen and Oxygen have very similar properties.
:
:

- Input box **SutherlandRefTemperature**.

: The temperature, T0, at which the **SutherlandRefViscosity** was determined.
:
:

- Input box **SutherlandRefViscosity**.

: The empirical reference viscosity, μ0, determined at the **SutherlandRefTemperature**.
:
:

- Input box **SutherlandTemperature**.

: Sometimes referred to as the Sutherland constant, S, is an effective temperature, which is characteristic of the gas.

### Predefined fluid library

- Drop-down box

: The fluid properties for a number of components exist within the **Predefined fluid library**. Selecting a fluid from the drop-down, will automatically populate the **Fluid properties** input boxes above

- Reference data

: Below the drop-down, the reference conditions for the fluid selected are given. e.g. for incompressible Seawater it states "Sea water (30%) 20 Degrees Celsius 1 atm".

## Notes

- The input boxes and options available in the Fluid Properties task panel are dependent on the options selected in the Physics Model task panel. To assist with workflow, we recommend that you complete the Physics Model task panel before completing this task panel.

PhysicsModel SolverControl CfdOF CfdOF

- **Menu:** Analysis container, CFD mesh, Mesh refinement, Interface dynamic refinement, Shockwave dynamic refinement, Select models, Add fluid properties, Fluid boundary, Initialise, Initialisation zone, Porous zone, Mean velocity force, Reporting function, Cfd scalar transport function, Solver job control

---

- **Additional:** Features, Install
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
