# Std LinkMake
<!-- source: https://wiki.freecad.org/Std_LinkMake | version: 26.3 | category: User_Documentation -->

Part DatumPoint LinkMakeRelative Std Edit Menu

| Std LinkMake |
| Menu location |
|---|
| Edit → Create → Link Actions → Make Link |
| Workbenches |
|---|
| All |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| Std Part, Std Group, PartDesign Body |
|  |

## Description

Std LinkMake creates an App Link, a type of object that references or links to another object in the same document, or in another document. It is especially designed to efficiently duplicate a single object multiple times, which helps with the creation of complex assemblies from smaller subassemblies, and from multiple reusable components like screws, nuts, and similar fasteners.

The App Link object was introduced in v0.19; in the past, simple duplication of objects could be achieved with Draft Clone, but this is a less efficient solution due to its implementation, which essentially creates a copy of the internal Shape of the source object. Instead, a Link directly references the original Shape, so it is more memory-efficient.

By itself the Link object can behave like an array, duplicating its base object many times; this can be done by setting its Data**Element Count** property to `1` or larger. This "Link Array" object can also be created with the different array tools of the Draft Workbench, for example, Draft OrthoArray, Draft PolarArray, and Draft CircularArray.

When used with the PartDesign Workbench, Links are intended to be used with PartDesign Bodies, so it is recommended to set View**Display Mode Body** to `Tip` to select the features of the entire Body, and not the individual features. To create arrays of the internal PartDesign Features, use PartDesign LinearPattern, PartDesign PolarPattern, and PartDesign MultiTransform.

The Std LinkMake tool is not defined by a particular workbench, but by the base system, thus it is found in the **Structure toolbar** that is available in all workbenches.

## Usage

With selection:

1. Select an object in the Tree View or 3D View for which you wish to create a Link.
2. There are several ways to invoke the command:

  - Press the Make Link button.
  - Select the **Edit → Create → Link Actions →  Make Link** option from the menu. introduced in 26.3

3. The produced object has the same icon as the original object, but has an arrow overlay indicating it is a Link.

Without selection:

1. Make sure no object is selected.
2. Invoke the command as explained above.
3. An empty Link is created.
4. Go to the Property View, then click on the Data**Linked Object** property to open the Link selection dialog to choose an object, then press OK.
5. Instead of choosing an entire object in the Tree View, you can also pick subelements (vertices, edges, or faces) of a single object in the 3D View. In this case, the Link will duplicate only these subelements, and the arrow overlay will be different. This can also be done with Std LinkMakeRelative.

(1) An object, (2) an empty Link, (3) a full Link to the first object (with overriding material), and (4) a Link to only some subelements of the object. The empty Link is not tied to the real object so it is not displayed in the 3D View.

## Usage: external documents

1. Start with a document that has at least one object which will be the source of the Link.
2. Open a new document or an existing document. For easier handling, use Std TreeMultiDocument to show both documents in the Tree View. Before you proceed, save both documents. The Link won't be able to find its source and target unless both documents are saved on disk.
3. In the first document, select the object that you wish to link; then switch tabs in the Main View Area to switch to the second document.
4. Invoke the command as explained above.
5. The produced object has the same icon as the original object, but has an additional arrow overlay indicating it is a Link coming from an external document.

*Notes:*

- When saving the document with the Link, it will also ask to save the source document which contains the original object.
- To include the original object in the document with the Link, use Std LinkImport or Std LinkImportAll.
- Std LinkMake can be used on an existing Link object, in order to create a Link to a Link which ultimately resolves to the original object in the source document. This can be used with Std LinkMakeRelative to pick only certain subelements as well.

(1, 2) Two objects from a source document linked into a target document, (3) a Link to the second Link (with overriding material), and (4) a Link to the subelements of the second Link.

### Dragging and dropping

Instead of switching document tabs, you can create Links by performing a drag and drop operation in the Tree View: select the source object from the first document, drag it, then drop it into the second document's name while holding the Alt key in the keyboard.

Dragging and dropping results in different actions depending on the modifier key that is held.

- Without modifier key it simply moves the object from one document to the other; an inclined arrow is shown in the cursor.
- Holding the Ctrl key copies the object; a plus sign is shown in the cursor.
- Holding the Alt key creates a Link; a pair of chain links is shown in the cursor.

For the Ctrl and Alt modifiers, dragging and dropping can also be done with a single document. That is, dragging an object and dropping it into the same document's name can be used to create multiple copies or multiple Links to it.

## Copy on change

The **Copy on change** feature allows a Link to start as a lightweight reference and then fork into an independent object when specific modifications are made. This follows a "copy-on-write" philosophy, ensuring that variants only consume memory and file space when they actually diverge from the original (see original announcement on the FreeCAD forum).

### Property selection

For this mechanism to work, specific properties on the **Source** object must be marked as eligible for copying.

- In the Property View, right-click a property and select **Status → CopyOnChange**.
- When this status is active, any Link pointing to this object will monitor that property for changes. The exact behavior is defined by the Link's Data**LinkCopyOnChange** property.

### Workflow

The behavior of the Link is controlled by its Data**LinkCopyOnChange** property:

- **Disabled (Default):** the Link acts as a pure proxy. Any change to a property (including those marked as "CopyOnChange") is passed through to the original source object. It remains a lightweight reference. This relationship is still bidirectional at this point: changing a property on the Source object will also change it on the Link.
- **Enabled:** this is a latent monitoring state.

  - As long as only the **Source** is modified, the Link will track those changes and stay in sync.
  - The moment a "CopyOnChange" property is modified directly on the **Link**, the Link triggers a one-off **deep copy**, including the source object and its dependencies. It creates an internal, independent version of the source object with the new values. The connection to the Source has been severed, and the Link is no longer a lightweight reference. The Link’s status automatically switches to **Owned**.

- **Owned:** this indicates the Link has "taken ownership" of its data. It now possesses its own independent model and geometry. This state is generally set by the software once the deep copy has happened, but:

  - **Manual trigger:** the user can manually switch a Link from `Enabled` to `Owned` to force an immediate deep copy of the original model based on its current configuration.

- **Tracking:** a connected synchronization mode where the Link possesses its own copy but attempts to keep non-modified properties in sync with future edits made to the original.

These forked Link instances are also sometimes referred to as **Variant Links**. They can optionally be paired with a spreadsheet to use Configuration Tables.

The status of the Data**LinkCopyOnChange** property can be modified in the UI in two alternative ways:

- Select the Link object to modify, either in the Tree View or the 3D View, then use the Property View to change its value.
- Right-click the Link object in the Tree View, and on its context menu, navigate to the **Copy on Change** submenu entry. There you can switch between (at this time) `Enabled` and `Tracking`.

### Setting up the configurable object

The user can control exactly which objects and dependencies to copy when making the variant:

1. Right click the link with Data**LinkCopyOnChange** set to `Enabled`.
2. Select **Setup configurable object** context menu entry.
3. A dialog will pop up to let you choose which object to copy, to potentially exclude dependent or non-relevant objects from the copy.

### Shadowing properties

If a Link needs to have a different value than its source for a specific property (even if "CopyOnChange" is not used), a **manual override** can be performed, whereby the original property is shadowed by a replacement.

If a Link possesses a property with the **exact same name and type** as one on its source object, the Link will prefer its own local value and stop reading from the source. (see discussion on the FreeCAD forum).

**How to add an override in the UI:**

1. Select the Link in the Tree View.
2. Right-click anywhere in the Property View and select **Add property**.
3. Choose the **Type** and enter the **Name** to match the property you wish to override.
4. The property will now appear in the Link's list with its own independent value. It is no longer shown in green font in the Property View, to indicate this new state.

With this override, Links can still behave as lightweight references without triggering a deep copy. Yet they can selectively use their own independent properties, disconnected from the source object.

### Prototype workflow

For projects that require variant links, a two-level structure is recommended:

1. **The inventory (prototypes):** create a group at the root of your document to act as an inventory. Place your base parts here. If you need a variation (e.g., a screw with a different length), create a Link to the base part, set its Data**LinkCopyOnChange** to `Enabled` (or `Owned`), and modify the length. This Link is the **prototype**.
2. **The Instances:** use regular (Data**LinkCopyOnChange**=`Disabled`) Links that point to the prototypes, to place them in the model.

This is advantageous in terms of:

- **Performance:** most instances remain lightweight references to a shared Prototype.
- **Maintenance:** if the fundamental design of a part requires changes, only the original source prototype needs to be changed. All instances throughout the project will update automatically.

## Groups

Std LinkMake can be used on Std Parts in order to quickly duplicate groups of objects positioned in space, that is, assemblies.

Link created from a Std Part; the objects are not duplicated but they are listed under the original container and under the Link container.

A regular Std Group does not possess a Data**Placement** property, so it cannot control the position of the objects inside of it. However, when Std LinkMake is used with Std Group, the resulting Link behaves essentially like a Std Part, and can also be moved in space.

Link created from a Std Group; the objects are not duplicated but they are listed under the original container and under the Link container. The Link (with overriding material) can be moved in space, just like a Std Part.

A Link to a Std Part will keep the visibility of the objects synchronized with the original Part; so if you hide one object in a Link, it will be hidden in all Links and in the original object. On the other hand a Link to a Std Group will allow independent control of the visibilities.

Left: Std Part with two objects, and two Links to the Part; the visibility of the objects is synchronized. Right: Std Group with two objects, and two Links to the Group; the visibility of the objects is independently controlled in each group.

## Overriding appearance

When a Link is created, by default the View**Override Material** is `false`, so the Link will have the same appearance as the original Data**Linked Object**.

When View**Override Material** is set to `true`, the View**Shape Material** property will now control the appearance of the Link.

Regardless of the state of View**Override Material**, it is possible to individually set the appearance of the subelements (vertices, edges, faces) of a Link.

1. Select the Link in the Tree View. Open the context menu (right-click), and pick **Override colors**.
2. Now pick the individual subelements that you want in the 3D View, press Edit, and change the properties including transparency.
3. To remove the custom attributes, select the elements in the list, and press Remove.
4. When you are satisfied with the result, press OK to close the dialog.

*Note:* as of v0.19, the coloring of the subelements is subject to the topological naming problem so it should be done as the last modeling step, when the model is not subject to change any more.

(1) An original object, (2) a Link with overriding material, and (3) a second Link with individual modified subelements.

## Link array

See also: Draft OrthoArray.

When a Link is created, by default its Data**Element Count** is `0`, so only a single Link object will be visible in the Tree View.

Given that Data**Show Element** is `true` by default, when Data**Element Count** is set to `1` or more, automatically more Links will be created below the first one; each new Link can be placed in the desired position by changing its own Data**Placement** property.

In similar way, each element of the array can have its own appearance changed, either by the View**Override Material** and View**Shape Material** properties, or by using the **Override colors** menu on the entire array and then selecting individual faces; this is described in Overriding appearance.

(1) Original object, and (2, 3, 4) a Link array with three elements, each in a different position. The first Link has overridden material and transparent faces, the other two have custom face colors.

Once you are satisfied with the placement and properties of the Link elements in the array, you may change Data**Show Element** to `false` in order hide the individual Links in the Tree View; this has the benefit of making the system more responsive, particularly if you have many objects in the document.

When creating this type of Link array, you must place each of the elements manually; however, if you would like to use specific patterns to place the copies, you may use the array tools of the Draft Workbench, like Draft OrthoArray, Draft PolarArray, and Draft CircularArray; these commands can create normal copies or Link copies depending on the options at creation time.

### Visibility

When Data**Show Element** is `true` and individual elements are listed in the Tree View in a Link Array, each Link can be shown or hidden by pressing the Space bar in the keyboard.

Another way to hide the individual elements is using the **Override colors** menu.

1. Select the array, open the **Override colors** menu (right click).
2. In the 3D View, pick any subelement from any Link in the array.
3. Press Hide. An icon of an eye  should appear, indicating that this element has been hidden from the 3D View. The object will temporarily show itself when the cursor hovers over the  icon.
4. You can click OK to confirm the operation and close the dialog. The Link will remain hidden even if it is shown as visible in the Tree View.

Element color dialog that is available when opening the context menu of a Link object in the Tree View.

If you wish to restore the visibility of this array element, enter the dialog once more, pick the eye icon, then click on Remove to remove the hidden status, and click OK to confirm and close the dialog. The element will be visible in the 3D View again.

When the Link is for a Std Part or a Std Group, the **Override colors** menu works in similar way as with arrays; it allows controlling the face color, entire object color, and visibility of the objects in the group.

A Std Part containing three objects, and a Link to that Part; in the Link, (1) the first object is made invisible, (2) the second object has some subelements with different colors, (3) the entire third object has a different color and level of transparency.

## Properties

An App Link (`App::Link` class) is derived from the basic App DocumentObject (`App::DocumentObject` class), therefore it has the latter's basic properties like Data**Label** and Data**Label2**.

The following are the specific properties available in the Property View. Hidden properties can be shown by using the **Show hidden** command in the context menu of the Property View.

See Part Feature for an explanation of some of the properties listed below.

### Data

 Link

- Data**Linked Object** (`XLink`): it indicates the source object of the App Link; this can be an entire object, or a subelement of it (vertex, edge, or face).
- Data**Link Claim Child** (`Bool`): claim the linked object as a child.
- Data**Link Transform** (`Bool`): it defaults to `false`, in which case the Link will override the Data**Linked Object'**s own placement. If it is set to `true`, the Link will be placed in the same position as the Data**Linked Object**, and its placement will be relative to the Data**Linked Object'**s placement. This can also be achieved with Std LinkMakeRelative.
- Data (Hidden)**Link Placement** (`Placement`): it is an offset applied on top of the Data**Placement** of the Data**Linked Object**. This property is normally hidden but appears if Data**Link Transform** is set to `true`; in this case, Data**Placement** now becomes hidden.
- Data**Placement** (`Placement`)
- Data**Show Element** (`Bool`): it defaults to `true`, in which case the Tree View will show the individual Link copies, as long as Data**Element Count** is `1` or larger.
- Data**Element Count** (`IntegerConstraint`): element count. It defaults to `0`. If it is `1` or larger, the App Link will behave like an array, and will duplicate the same Data**Linked Object** many times. If Data**Show Elements** is `true`, each element in the array will be displayed in the Tree View, and each can have its own Data**Placement** modified. Each Link copy will have a name based on the Link's Name, augmented by `_iN`, where `N` is a number starting from `0`. For example, with a single `Link`, the copies will be named `Link_i0`, `Link_i1`, `Link_i2`, etc.
- Data**Link Execute** (`String`): name of the execute function that will run for this particular Link object. It defaults to `'appLinkExecute'`. Set it to `'None'` to disable it.
- Data (Hidden)**Colored Elements** (`LinkSubHidden`): list of Link elements that have had their color overriden.
- Data**Link Copy On Change** (`Enumeration`):

  - `Disabled`: disable the creation of a copy of the linked object, triggered by a change of any of its properties set as `CopyOnChange`.
  - `Enabled`: enable a deep copy of the linked object if any of its properties marked as `CopyOnChange` are changed. After the deep copy is performed, there won't be any linkage between the original and the copied object. Therefore, changes in the original object won't be reflected in the copies. Note: this is a preparatory state, the actual copy will only happen once `CopyOnChange` properties are changed. See the `Owned` state.
  - `Owned`: indicates that the linked object has been copied, and the copy is owned by the Link. This state is set by the Link automatically, not by the user. The workflow is as follows: if the state is `Enabled` and the user modifies any properties previously set as `CopyOnChange`, then the state is changed to `Owned`. That's the point in time when the Link will perform the deep copy of the linked object. In this state, the link will not try to sync any changes of the original linked object back to the copy.
  - `Tracking`: same as `Enabled`, but additionally the copy will be automatically refreshed if the original source object changes.

- Data (Hidden)**Link Copy On Change Source** (`XLink`): the copy on change source object.
- Data (Hidden)**Link Copy On Change Group** (`Link`): linked to a internal group object for holding on change copies.
- Data (Hidden)**Link Copy On Change Touched** (`Bool`): indicating the copy on change source object has been changed.
- Data**Scale** (`Float`): it defaults to `1.0`. It is a factor for uniform scaling in each direction `X`, `Y`, and `Z`. For example, a cube of `2 mm` x `2 mm` x `2 mm`, that is scaled by `2.0`, will result in a shape with dimensions `4 mm` x `4 mm` x `4 mm`.
- Data (Hidden)**Scale Vector** (`Vector`): the scale factor for each component `(X, Y, Z)` for all Link elements when Data**Element Count** is `1` or larger. If Data**Scale** is other than `1.0`, this same value will be used in the three components.
- Data**Scale List** (`VectorList`): the scale factor for each Link element.
- Data**Visibility List** (`BoolList`): the visibility state of each Link element.
- Data**Placement List** (`PlacementList`): the placement for each Link element.
- Data (Hidden)**Element List** (`LinkList`): the list of Link elements.
- Data (Hidden)**_ Link Touched** (`Bool`): TBD.
- Data (Hidden, ReadOnly)**_ Child Cache** (`LinkList`): TBD.
- Data (Hidden)**_ Link Owner** (`Integer`): TBD.

Base

- Data (Hidden)**Proxy** (`PythonObject`)

The App Link object will additionally show the properties of the original Data**Linked Object**, so the Property View may have groups of properties like Attachment, Box, Draft, etc.

### View

 Link

- View**Draw Style** (`Enumeration`)
- View**Line Width** (`FloatConstraint`)
- View**Override Material** (`Bool`): it defaults to `false`; if set to `true` it will override the Data**Linked Object'**s material, and it will display the colors defined in View**Shape Material**.
- View**Point Size** (`FloatConstraint`)

- View**Shape Material** (`Material`)

Base

- View (Hidden)**Child View Provider** (`PersistentObject`): TBD.
- View (Hidden, ReadOnly)**Material List** (`MaterialList`): if individual materials have been added, they will be listed here.
- View (Hidden, ReadOnly)**Override Color List** (`ColorList`): if the individual faces or edges of the link have been overridden they will be listed here.
- View (Hidden, ReadOnly)**Override Material List** (`BoolList`): if the individual materials of the link have been overridden they will be listed here.

Display Options

- View**Display Mode** (`Enumeration`): `'Link'` or `'ChildView'`.
- View**Show In Tree** (`Bool`)
- View**Visibility** (`Bool`)

Selection

- View**On Top When Selected** (`Enumeration`)
- View**Selection Style** (`Enumeration`)

It will additionally show the view properties of the original Data**Linked Object**.

## Inheritance

An App Link is formally an instance of the class `App::Link`, whose parent is the basic App DocumentObject (`App::DocumentObject` class). It is a very low level object, which can be used with most other document objects.

Simplified diagram of the relationships between the core objects in the program. The `App::Link` object is a core component of the system, it does not depend on any workbench, but it can be used with most objects created in all workbenches.

## Scripting

See also: FreeCAD Scripting Basics, and scripted objects.

See Part Feature for the general information.

An App Link is created with the `addObject()` method of the document. It can define its Data**Linked Object** by overriding its `LinkedObject` attribute, or by using its `setLink` method.

```
import FreeCAD as App

doc = App.newDocument()
bod1 = App.ActiveDocument.addObject("Part::Box", "Box")
bod2 = App.ActiveDocument.addObject("Part::Cylinder", "Cylinder")
bod1.Placement.Base = App.Vector(10, 0, 0)
bod2.Placement.Base = App.Vector(0, 10, 0)

obj1 = App.ActiveDocument.addObject("App::Link", "Link")
obj2 = App.ActiveDocument.addObject("App::Link", "Link")

obj1.LinkedObject = bod1
obj2.setLink(bod2)
obj1.Placement.Base = App.Vector(-10, -10, 0)
obj2.Placement.Base = App.Vector(10, -10, 0)
obj1.ViewObject.OverrideMaterial = True
App.ActiveDocument.recompute()

```

The basic `App::Link` doesn't have a Proxy object so it can't be fully used for sub-classing.

Therefore, for Python subclassing, you should create the `App::LinkPython` object.

```
import FreeCAD as App

doc = App.newDocument()
obj = App.ActiveDocument.addObject("App::LinkPython", "Link")
obj.Label = "Custom label"

```

Property shadowing example. The `appLinkExecute` function is executed when the Link is recomputed.

```
def appLinkExecute(self, obj, linkObj, index, linkElement)
  properties = linkObj.PropertiesList
  # This is assuming all these properties you want to add exists in obj
  # You don't need to hide the original property. The action of adding a property of the same name will hide the linked property.
  for prop in ("XYZ", "MNO", "PQR"):
    if prop not in properties:
      linkObj.addProperty(obj.getTypeIdOfProperty(prop), prop, obj.getGroupOfProperty(prop))

   # now do what you like...

```

## Further reading

If you want to skip the historical details, go to the user-oriented introduction to links.

The App Link object was introduced after 2 years of development and prototyping. This component was thought and developed almost single-handedly by user *realthunder*. The motivations and design implementations behind this project are described in his GitHub page, Link. In order to accomplish this feature, several core changes to FreeCAD were made; these were also extensively documented in Core-Changes.

The App Link project started after the redesign of the PartDesign Workbench was complete in v0.17. The history of App Link can be traced to some essential forum threads:

- Why an object can only be inside one App::Part? (March 2017)
- Introducing App::Link/XLink (March 2017)
- Links (May 2017)
- Realthunder Link implementation: Architecture discussion (June 2017)
- PR #876: Link, stage one, context aware selection (July 2017)
- Preview: Link, stage two, API groundwork (July 2017)
- Assembly3 preview (December 2017)
- Merging of my Link branch (June 2018)

Finally, the pull request and merge happened:

- App::Link: the big merge, old thread (July 2019), pull request #2350 (the BIG merge), LinkMerge branch.
- App::Link: the big merge, main thread (July 2019)
- A simple path description of Link, 019, Link stage, Asm3, merge? (August 2019)
- PR#2559: expose link and navigation actions, an introduction to the Link feature in 0.19 (September 2019).

Other miscellaneous "links" about Link include:

- Dynamic Linked Object: A pattern with Link and assemblies that aims to reduce duplication of assembly related logic such as orientation, positioning, or number of instances.

Part DatumPoint LinkMakeRelative Std Edit Menu Std Base

- **File:** New Document, Open, Open Recent, Close, Close All, Save, Save As, Save Copy, Save All, Revert, Import, Export,Merge Document, Document Information, Print, Print Preview, Export PDF, Exit

---

- **Edit:**

  - **Miscellaneous:** Undo, Redo, Cut, Copy, Paste, Duplicate Object, Delete, Recompute, Box Selection, Box Element Selection, Select All, Transform, Placement, Align To, Send to Python Console, Properties, Toggle Edit Mode, Edit Mode, Preferences
  - **Create:** New Part, New Group, Variable Set, Annotation Label, Text Document

    - **Datums:** Coordinate System, Datum Plane, Datum Line, Datum Point
    - **Link Actions:** Make Link, Make Sub-Link, Replace With Link, Unlink, Import Link, Import All Links

---

- **View:**

  - **Miscellaneous:** New 3D View, Orthographic View, Perspective View, Fullscreen, Bounding Box, Toggle Axis Cross, Clipping View, Texture Mapping, Toggle Navigation/Edit Mode, Material, Appearance, Random Color, Appearance per Face, Toggle Transparency, Workbench, Status Bar
  - **Standard Views:** Fit All, Fit Selection, Align to Selection, Isometric, Dimetric, Trimetric, Home, Front, Top, Right, Rear, Bottom, Left, Rotate Left, Rotate Right, Store Working View, Recall Working View
  - **Freeze Display:** Save Views, Load Views, Freeze View, Clear Views
  - **Draw Style:** As Is, Points, Wireframe, Hidden Line, No Shading, Shaded, Flat Lines
  - **Stereo:** Stereo Red/Cyan, Stereo Quad Buffer, Stereo Interleaved Rows, Stereo Interleaved Columns, Stereo Off, Issue Camera Position
  - **Zoom:** Zoom In, Zoom Out, Box Zoom
  - **Document Window:** Docked, Undocked, Fullscreen
  - **Visibility:** Toggle Visibility, Show Selection, Hide Selection, Select Visible Objects, Toggle All Objects, Show All Objects, Hide All Objects, Toggle Selectability
  - **Toolbars:** File, Edit, Clipboard, Workbench, Macro, View, Individual Views, Structure, Help, Lock Toolbars
  - **Panels:** Tree View, Property View, Model, Selection View, Python Console, Report View, Tasks, DAG View
  - **Overlay Docked Panel:** Toggle Overlay for All Panels, Toggle Transparent Panels, Toggle Overlay, Toggle Transparent Mode, Bypass Mouse Events in Overlay Panels, Toggle Left, Toggle Right, Toggle Top, Toggle Bottom
  - **Link Navigation:** Go to Linked Object, Go to Deepest Linked Object, Select All Links
  - **Tree View Actions:** Sync View, Sync Selection, Sync Placement, Preselection, Record Selection, Single Document, Multi Document, Collapse/Expand, Initiate Dragging, Go to Selection, Selection Back, Selection Forward

---

- **Tools:** Addon Manager, Measure, Clarify Selection, Quick Measure, Units Converter, Load Image, Save Image, View Turntable, Scene Inspector, Dependency Graph, Export Dependency Graph, Document Utility, Edit Parameters, Customize

---

- **Macro:** Record Macro, Macros, Recent Macros, Execute Macro, Attach to Remote Debugger, Debug Macro, Stop Debugging, Step Over, Step Into, Toggle Breakpoint

---

- **Windows:** Next, Previous, Tile, Cascade, Choose Open Window

---

- **Help:** What's This, Start Page, Users Documentation, FreeCAD Forum, Report an Issue, Restart in Safe Mode, Developers Handbook, Python Modules Documentation, FreeCAD Website, Donate to FreeCAD, About FreeCAD

---

- **Additional:**

  - **Miscellaneous:** Recompute, Link Group, Select All Instances, Toggle Suppressed, Toggle Freeze
  - **Selection Filter:** Vertex Selection, Edge Selection, Face Selection, No Selection Filters
  - **Expression Actions:** Copy Selected, Copy Active Document, Copy All Documents, Paste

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
