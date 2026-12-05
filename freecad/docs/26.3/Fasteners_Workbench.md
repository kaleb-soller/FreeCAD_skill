# Fasteners Workbench
<!-- source: https://wiki.freecad.org/Fasteners_Workbench | version: 26.3 | category: User_Documentation -->

Fasteners Workbench icon

## Introduction

The Fasteners Workbench is an external workbench that can add various fasteners to parts.

The optional single toolbar layout of the workbench.
 Fasteners with metric dimensions have orange icons.
 Fasteners with inch dimensions have green icons.
 Fasteners with BSP threads have blue icons.

## Installation

1. Install the Fasteners Workbench via the Addon Manager. For manual installation see Installing more workbenches.
2. Restart FreeCAD.
3. Select the Fasteners Workbench from the Workbench dropdown list.
4. Optionally change the toolbar and menu layout:

  1. Go to: **Edit → Preferences → Fasteners → General settings**.
  2. Select one of the available **Toolbar screw icons grouping** options:

    - **None**: All fasteners appear in a single toolbar. To see all available buttons use the >> button to expand it.
    - **Separate toolbars**: Fasteners are grouped in several toolbars. This is the default layout.
    - **Dropdown buttons**: Fasteners are grouped in toolbars with flyouts.

  3. Optionally uncheck one or more **Fastener standards shown in toolbars** options. Unchecked standards are still available from the menu.
  4. Restart FreeCAD.

## Usage

Fasteners can be attached or unattached. Attached fasteners have a Data**Base Object**, a circular edge, and their Data**Placement** is dynamically linked to that object. The Move fastener command can be used to attach or detach a fastener.

### Unattached fasteners

1. Select the desired fastener by clicking its button or by picking it from the menu, or by selecting it from the dialog box of the Search Fasteners command.
2. A fastener is created at the origin.
3. Optionally change the dimensions and other properties of the fastener:

  1. Select the fastener.
  2. Go to the **Data** tab of the Property View.
  3. Change the required properties.

### Attached fasteners

On the left two selected circular edges. On the right the attached fasteners.

1. Specify if the selected holes are tap holes or pass holes by selecting Match for tap hole or Match for pass hole respectively (not used for countersunk screws).
2. Select one or more circular edges and/or faces with circular edges. For countersunk screws the top edge of the chamfered hole must be selected.
3. Select the desired fastener by clicking its button or by picking it from the menu, or by selecting it from the dialog box of the Search Fasteners command.
4. A fastener is attached to each of the selected circular edges.
5. The default dimensions of each fastener depend on the radius of the circular edge it is attached to. Countersunk screws are matched by their head diameter, other fasteners are matched by their shaft diameter.
6. Optionally change the dimensions and other properties of the fasteners. See above.
7. Fasteners that appear upside-down can be inverted with the Invert fastener command or by changing their Data**Invert** property.
8. Optionally change the Data**Offset** property to create space between the fasteners and the edges they are attached to.

## Notes

- To generate threads, the Data**Thread** property of a fastener must be changed to `true`. Generating threads is costly. Recomputes take much longer if there are many fasteners with threads in a document.
- The Data**Invert** property and the Data**Offset** property are ignored for unattached fasteners.

## Commands

- Invert fastener: Invert the orientation of attached fasteners.

- Move fastener: Move and attach a fastener to a circular edge. Can also be used to detach a fastener.

- Simplify shape: Create non-parametric copies of fasteners.

- Restore fasteners: Restore fastener objects saved without the Fasteners Workbench.

- Match for tap hole: Consider circular edges to be tap holes when new fasteners are attached to them.

- Match for pass hole: Consider circular edges to be pass holes when new fasteners are attached to them.

- Generate BOM: Create a spreadsheet with a bill of materials for the fasteners in the document.

- Screw calculator: Show a calculator to determine the tap hole size of screws.

- 3D Print Settings: Show 3D print settings for threads.

- Change fastener parameters: Change the parameters of fasteners.

- Search Fasteners: Search and insert fasteners by name or description.

## Fasteners

Fasteners with metric dimensions have orange icons. Fasteners with inch dimensions have green icons. Fasteners with BSP threads have blue icons.

### Miscellaneous head bolts

- **ASME B18.2.1.1** UNC square head bolt.

- **ASME B18.5** UNC Round head square neck bolt.

- **DIN 478** Square head bolt with collar.

- **DIN 603** Round head square neck bolt.

- **ISO 2342** Headless screw with shank

### Hexagon head screws and bolts

- **ASME B18.2.1.6** UNC hexagon head screw.

- **ASME B18.2.1.8** UNC hexagon head screw with flange.

- **DIN 571** Hexagon head wood screw.

- **DIN 933** Hexagon head screw.

- **DIN 961** Hexagon head screw.

- **EN 1662** Hexagon head bolt with flange, small series.

- **EN 1665** Hexagon head bolt with flange, heavy series.

- **ISO 4014** Hexagon head bolt. *Product grades A and B.*

- **ISO 4015** Hexagon head bolt with reduced shank.

- **ISO 4016** Hexagon head bolt. *Product grade C.*

- **ISO 4017** Hexagon head screw. *Product grades A and B.*

- **ISO 4018** Hexagon head screw. *Product grade C.*

- **ISO 4162** Hexagon bolt with flange, small series. *Product grade A with driving feature of product grade B.*

- **ISO 8676** Hexagon head screw with fine pitch thread. *Product grades A and B.*

- **ISO 8765** Hexagon head bolt with fine pitch thread.

- **ISO 15071** Hexagon bolt with flange, small series. *Product grade A.*

- **ISO 15072** Hexagon bolt with flange and fine pitch thread, small series. *Product grade A.*

### Hexagon socket screws

- **ASME B18.3.1A** UNC hexagon socket head cap screw.

- **ASME B18.3.1G** UNC hexagon socket head cap screw with low head.

- **ASME B18.3.2** UNC hexagon socket countersunk head screw.

- **ASME B18.3.3A** UNC hexagon socket button head screw.

- **ASME B18.3.3B** UNC hexagon socket button head screw with flange.

- **ASME B18.3.4** UNC hexagon socket head shoulder screw.

- **DIN 6912** Hexagon socket head cap screw with low head with center.

- **DIN 7984** Hexagon socket head cap screw with low head.

- **ISO 2936** Hexagon socket screw key.

- **ISO 4762** Hexagon socket head cap screw.

- **ISO 7379** Hexagon socket head shoulder screw.

- **ISO 7380-1** Hexagon socket button head screw.

- **ISO 7380-2** Hexagon socket button head screw with flange.

- **ISO 10642** Hexagon socket countersunk head screw.

### Hexalobular socket head screws

- **ISO 14579** Hexalobular socket head cap screw.

- **ISO 14580** Hexalobular socket cheese head screw.

- **ISO 14581** Hexalobular socket countersunk flat head screw.

- **ISO 14582** Hexalobular socket countersunk head screw, high head.

- **ISO 14583** Hexalobular socket pan head screw.

- **ISO 14584** Hexalobular socket raised countersunk head screw.

### Slotted head screws

- **ASME B18.6.1.2** Slotted flat countersunk head wood screw.

- **ASME B18.6.1.4** Slotted oval countersunk head wood screw.

- **ASME B18.6.3.1A** UNC slotted countersunk flat head screw.

- **ASME B18.6.3.4A** UNC slotted oval countersunk head screw.

- **ASME B18.6.3.9A** UNC slotted pan head screw.

- **ASME B18.6.3.10A** UNC Slotted fillister head screw.

- **ASME B18.6.3.12A** UNC Slotted truss head screws.

- **ASME B18.6.3.16A** UNC Slotted round head screw.

- **DIN 84 (superseded by ISO 1207)** Slotted cheese head screw. *Product grade A.*

- **DIN 96** Slotted half round head wood screw.

- **GOST 1144-1** Slotted half round head wood screw.

- **GOST 1144-2** Slotted half round head wood screw.

- **ISO 1207** Slotted cheese head screw. *Product grade A.*

- **ISO 1580** Slotted pan head screw. *Product grade A.*

- **ISO 2009** Slotted countersunk flat head screw. *Product grade A.*

- **ISO 2010** Slotted raised countersunk head screw. *Product grade A.*

### H cross head screws

- **ASME B18.6.1.3** Flat countersunk head wood screw.

- **ASME B18.6.1.5** Oval countersunk head wood screw.

- **ASME B18.6.3.1B** UNC flat countersunk head screw.

- **ASME B18.6.3.4B** UNC oval countersunk head screw.

- **ASME B18.6.3.9B** UNC pan head screw.

- **ASME B18.6.3.10B** UNC fillister head screw.

- **ASME B18.6.3.12C** UNC truss head screws.

- **ASME B18.6.3.16B** UNC round head screw.

- **DIN 967** Pan head screw with collar.

- **DIN 7996** Pan head wood screw.

- **GOST 1144-3** Pan head wood screw.

- **GOST 1144-4** Pan head wood screw.

- **ISO 7045** Pan head screw. *Product grade A.*

- **ISO 7046** Countersunk flat head screw. *Product grade A.*

- **ISO 7047** Raised countersunk head screw. *Product grade A.*

- **ISO 7048** Cheese head screw.

- **ISO 7049-C** Pan head self tapping screws with conical point.

- **ISO 7049-F** Pan head self tapping screws with flat point.

- **ISO 7049-R** Pan head self tapping screws with rounded point.

### Set screws

- **ASME B18.3.5A** UNC hexagon socket set screw with flat point.

- **ASME B18.3.5B** UNC hexagon socket set screw with cone point.

- **ASME B18.3.5C** UNC hexagon socket set screw with dog point.

- **ASME B18.3.5D** UNC hexagon socket set screw with cup point.

- **ISO 4026** Hexagon socket set screw with flat point.

- **ISO 4027** Hexagon socket set screw with cone point.

- **ISO 4028** Hexagon socket set screw with dog point.

- **ISO 4029** Hexagon socket set screw with cup point.

- **ISO 4766** Slotted socket set screw with flat point.

- **ISO 7434** Slotted socket set screw with cone point.

- **ISO 7435** Slotted socket set screw with long dog point.

- **ISO 7436** Slotted socket set screw with cup point.

### Thumb screws

- **DIN 464** Knurled thumb screw, high type.

- **DIN 465** Slotted knurled thumb screw, high type.

- **DIN 653** Knurled thumb screw, low type.

### Ground screws

- **Ground Screw** Round plate ground screw.

### Nuts

- **ASME B18.2.2.1A** UNC hexagon machine screw nut.

- **ASME B18.2.2.1B** UNC square machine screw nut.

- **ASME 18.2.2.2** UNC square nut.

- **ASME B18.2.2.4A** UNC hexagon nut.

- **ASME B18.2.2.4B** UNC hexagon thin nut.

- **ASME 18.2.2.5** UNC hexagon castle nut.

- **ASME 18.2.2.12** UNC hexagon nut with flange.

- **ASME 18.2.2.13** UNC hexagon coupling nut.

- **ASME 18.6.9A** Wing nut, type A.

- **DIN 315** Wing nut.

- **DIN 557** Square nut.

- **DIN 562** Square nut.

- **DIN 917** Cap nut, low form.

- **DIN 928** Square weld nut.

- **DIN 929** Hexagon weld nut.

- **DIN 934 (superseded by ISO 4035 and ISO 8673)** Hexagon thin nut chamfered. *Product grades A and B.*

- **DIN 935** Hexagon castle nut.

- **DIN 985** Nyloc nut.

- **DIN 1587** Cap nut.

- **DIN 6330** Hexagon nut 1.5d high.

- **DIN 6331** Hexagon with collar 1.5d high.

- **DIN 6334** Hexagon coupling nut.

- **DIN 7967** Self-locking counter nut.

- **EN 1661** Hexagon nut with flange.

- **GOST 11860-1** Cap nut.

- **ISO 4032** Hexagon nut, style 1. *Product grades A and B.*

- **ISO 4033** Hexagon high nut, style 2. *Product grades A and B.*

- **ISO 4034** Hexagon nut, style 1.

- **ISO 4035** Hexagon thin nut chamfered, style 0. *Product grades A and B.*

- **ISO 4161** Hexagon nut with flange.

- **ISO 7040** Prevailing torque type hexagon nut (with non-metallic insert).

- **ISO 7041** Prevailing torque type hexagon nut (with non-metallic insert), style 2.

- **ISO 7043** Prevailing torque type hexagon nut with flange (with non-metallic insert).

- **ISO 7044** Prevailing torque type all-metal hexagon nut with flange.

- **ISO 7719** Prevailing torque type all-metal hexagon nut.

- **ISO 7720** Prevailing torque type all-metal hexagon nut, style 2.

- **ISO 8673** Hexagon nut with fine pitch thread, style 1. *Product grades A and B.*

- **ISO 8674** Hexagon high nut with fine pitch thread, style 2. *Product grades A and B.*

- **ISO 8675** Hexagon thin nut with fine pitch thread, style 0. *Product grades A and B.*

- **ISO 10511** Prevailing torque type hexagon thin nut (with non-metallic insert).

- **ISO 10512** Prevailing torque type hexagon nut with fine pitch thread (with non-metallic insert).

- **ISO 10513** Prevailing torque type all-metal hexagon nut with fine pitch thread.

- **ISO 10663** Hexagon nut with flange and fine pitch thread.

- **ISO 12125** Prevailing torque type hexagon nut with flange and fine pitch thread (with non-metallic insert).

- **ISO 12126** Prevailing torque type all-metal hexagon nut with flange and fine pitch thread.

- **ISO 21670** Hexagon weld nut with flange.

- **SAE J483a 1** Low cap nut.

- **SAE J483a 2** High cap nut.

### T-slot fasteners

- **DIN 508** T-slot nut.

- **GN 505** Serrated quarter-turn T-slot nut.

- **GN 505.4** Serrated T-slot bolt.

- **GN 506** T-Slot swivel nut.

- **GN 507** T-slot nut.

- **ISO 299** T-Slot nut.

### Washers

- **ASME B18.21.1.12A** UN washer, narrow series.

- **ASME B18.21.1.12B** UN washer, regular series.

- **ASME B18.21.1.12C** UN washer, wide series.

- **DIN 6319C** Spherical washer.

- **DIN 6319D** Conical seat.

- **DIN 6319G** Conical seat.

- **DIN 6340** Washer for clamping devices.

- **ISO 7089** Plain washer, normal series. *Product grade A.*

- **ISO 7090** Plain washer chamfered, normal series. *Product grade A.*

- **ISO 7092** Plain washer, small series. *Product grade A.*

- **ISO 7093-1** Plain washer, large series. *Product grade A.*

- **ISO 7094** Plain washer, extra large series. *Product grade C.*

- **ISO 8738** Plain washer for clevis pins.

- **NFE27-619** Countersunk washer.

### Rods, taps and dies

-  Inch threaded tap for creating internal threads.

-  Tool object to cut external inch threads.

-  UNC inch threaded rod.

-  DIN 975 metric threaded rod.

-  DIN 103 metric trapezoidal threaded rod.

-  Metric threaded tap for creating internal threads.

-  Tool object to cut external metric threads.

-  BSP threaded tap for creating internal threads.

-  Tool object to cut external BSP threads.

### Inserts

-  Heat staked insert.

-  Self-clinching nut.

-  Self-clinching standoff.

-  Self-clinching stud.

-  PCB spacer female/female.

-  PCB standoff female/male.

-  4 prong threaded wood insert (DIN 1624 Tee nuts).

### Retaining rings

- **DIN 471** External retaining ring.

- **DIN 472** Internal retaining ring.

- **DIN 6799** E-clip retaining ring.

### Nails

- **DIN 1143** Round plain head nail for use in automatic nailing machines.

- **DIN 1144-A** Nail for the installation of wood wool composite panels, 20mm round head.

- **DIN 1151-A** Round plain head wire nail.

- **DIN 1151-B** Round countersunk head wire nail.

- **DIN 1152** Round lost head wire nail.

- **DIN 1160-A** Clout or slate nail.

- **DIN 1160-B** Clout or slate wide head nail.

### Pins

- **ISO 1234** Split pin.

- **ISO 2338** Parallel pin.

- **ISO 2339** Taper pin.

- **ISO 2340A** Clevis pin.

- **ISO 2340B** Clevis pin without head (with split pin holes).

- **ISO 2341A** Clevis pin with head.

- **ISO 2341B** Clevis pin with head (with split pin hole).

- **ISO 8733** Parallel pin with internal thread, unhardened.

- **ISO 8734** Dowel pin.

- **ISO 8735** Parallel pin with internal thread, hardened.

- **DIN 7979** Parallel pin with internal thread, hardened.

- **ISO 8736** Taper pin with internal thread, unhardened.

- **ISO 8737** Taper pin with external thread, unhardened.

- **ISO 8739** Full-length grooved pin with pilot.

- **ISO 8740** Full-length grooved pin with chamfer.

- **ISO 8741** Half-length reverse taper grooved pin.

- **ISO 8742** Third-length center grooved pin.

- **ISO 8743** Half-length center grooved pin.

- **ISO 8744** Full-length taper grooved pin.

- **ISO 8745** Half-length taper grooved pin.

- **ISO 8746** Grooved pin with round head.

- **ISO 8747** Grooved pin with countersunk head.

- **ISO 8748** Coiled spring pin, heavy duty.

- **ISO 8750** Coiled spring pin, standard duty.

- **ISO 8751** Coiled spring pin, light duty.

- **ISO 8752** Slotted spring pin, heavy duty.

- **ISO 13337** Slotted spring pin, light duty.

### EJOT PT WN14xx screws for plastic

- **WN 1411A** H cross flanged head self tapping screw.

- **WN 1412A** H cross pan head self tapping screw.

- **WN 1413A** H cross flat countersunk head self tapping screw.

- **WN 1423** Hexalobular socket flat countersunk head self tapping screw.

- **WN 1446** Hex head self tapping screw.

- **WN 1447** Flanged hex head self tapping screw.

- **WN 1451** Hexalobular socket flanged head self tapping screw.

- **WN 1452** Hexalobular socket pan head self tapping screw.

- **WN 1453** Hexalobular socket raised countersunk head self tapping screw.

### Bushings

- **ISO 4379C** Plain bearing bushing, type C.

- **ISO 4379F** Plain bearing bushing, type F.

## Obsolete

- Make countersunk: Chamfer holes for countersunk screws. Not available in 0.5.13 and above.

## References

- Author: shaise

  - ScrewMaker: Ulrich Brammer
  - Workbench wrapper: Shai Seger

- Source code: https://github.com/shaise/FreeCAD_FastenersWB
- Bug reports and feature requests: https://github.com/shaise/FreeCAD_FastenersWB/issues
- Forum topic: https://forum.freecad.org/viewtopic.php?t=11429

## Links

- BOLTS: An open library for technical specifications.

Fasteners

- Invert fastener, Move fastener, Simplify shape, Restore fasteners, Match for tap hole, Match for pass hole, Generate BOM, Screw calculator, 3D Print Settings, Change fastener parameters, Search Fasteners
