# Cables CreateReports
<!-- source: https://wiki.freecad.org/Cables_CreateReports | version: 26.3 | category: User_Documentation -->

LayersExtended Cables

| Cables CreateReports |
| Menu location |
|---|
| Cable Support → Create Reports |
| Workbenches |
|---|
| Cables |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.4.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Create Reports command is designed to generate various reports in tabular form. The command takes as input all objects from the current document. The selection of a specific group of elements depends on the report in question. As a result, the Spreadsheet table is created. The created data can be exported to other spreadsheet applications for further processing.

### Available Reports

- **Report on elements**: Creates a list of all individual items belonging to one of the predefined groups. Additional properties are displayed in separate columns.
- **Report on quantities**: Creates a list of items grouped by their profile or preset together with Ifc Tag and Ifc Object Type properties. Each group occupies one row in the table. The "Length/Quantity" column shows the total value for the entire group. This makes it easy to count the number of identical items or their total length.
- **Report on placements**: It allows you to quickly check the attachments of all elements and their interdependencies. Very useful for finding unattached items.
- **Simple BOM**: Simple bill of materials. It is similar to report on quantities, but contains only the minimum number of required columns.

Whenever the dialog box is open, you can select any items from the list. Items selected there are also selected in the document. This enables the quick location of selected elements and the potential adjustment of their parameters. Exception: This does not work when "Simple BOM" is selected.

It is recommended to use **Ifc Tag** property as a product ID and **Ifc Object Type** as a product name to better classify individual objects.

### Additional options

- **Create a flat list**: By default, a table divided into sections is generated. This option removes the sections from the table and adds the section name to the profile or preset name in each line of the table. This option may be more convenient when further processing of the table in an external application is planned.
- **Create a PDF version**: In addition to creating a table formatted for printing, a TechDraw page is generated, and a PDF file is exported from it to the folder specified in the **Output folder** field. If multiple pages need to be generated, a separate **TechDraw Page** object and a separate PDF file are created for each one (see Notes for detais).

**IMPORTANT**: When using the PDF option, keep in mind that it removes some of the data from the table cells (see Notes).

## Usage

1. Run the Create Reports command by one of these methods:

  - Press the Create Reports button.
  - Select the **Cable Support → Create Reports** option from the menu.
  - Right-click in the Tree View or the 3D View and select the **Cable Support →  Create Reports** option from the context menu.

2. The **Cable Reports** dialog box opens.
3. Select the report.
4. Optionally select additional settings (see Description for details).
5. Press Create report button.

## Notes

- The **Create a PDF version** option removes excess content that does not fit within the table cells for display. If you plan to use the generated table for further processing, do not select the **Create a PDF version** option.
- Due to the limitations of FreeCAD and TechDraw Workbench it is not possible to generate a multi-page PDF file. If the result is not satisfactory, it is recommended to skip the **Create a PDF version** option and to process the exported table in an external spreadsheet application.
LayersExtended Cables
