<div align="center">
  <h1>Object Distance Measurement</h1>
  <p>A Blender add-on that calculates the internal (gap) and external (total span) distance between two selected MESH objects along a defined axis (X, Y, or Z).</p>
</div>

<br>

![](https://i.imgur.com/kStMysx.png)

## Why this Add-on?

When working with architectural models, industrial design, or complex assemblies in Blender, accurately determining the clearance between two components or the total space they occupy in a specific direction can be tedious, especially if the objects are rotated or scaled.

This add-on simplifies the process. By reading the objects' bounding boxes in the global world space, it instantly provides two crucial metrics, enabling faster clearance checks and dimensional verification.

![](https://i.imgur.com/kStMysx.png)

## Key Features

-  **Dual Measurement:** Calculates both the **Internal Distance** (the clear gap or minimum space between the two objects) and the **External Distance** (the total span from the minimum extent of one object to the maximum extent of the other).
-  **Axis-Specific:** Allows you to select the precise axis (**X, Y, or Z**) on which the measurement should be taken.
-  **Global Coordinates:** Utilizes the objects' **world matrix** to ensure accurate measurements, regardless the position, rotation or scale of the objects.
-  **Error Handling:** Notifies the user if fewer or more than two MESH objects are selected.
-  **UI Integration:** Resides in the standard View3D Sidebar for quick access.

<br>

## Visual Demo

Here you can see the tool in action, measuring the internal and external space of a room along the Y-axis:

<div>
    <img src="https://i.imgur.com/60dPc0u.png" alt="Blender Add-on UI Screenshot" width="500"/>
</div>

<br>

![](https://i.imgur.com/kStMysx.png)

## Installation

This is a standard Blender add-on that is installed via a PY file.

1. **Blender:** Open Blender.
2. **Preferences:** Go to `Edit` -> `Preferences`.
3. **Install:** In the `Add-ons` tab, select the `Install from disk` option.
4. **Browse:** Browse and select the `.py` file you downloaded.

<br>

## Usage

1. **Selection:** In the 3D viewport, select **exactly two MESH** objects.
2. **Access Panel:** Press the **N** key to open the Sidebar.
3. **Tab:** Navigate to the **Measurement** tab.
4. **Configuration:** In the "Distance measurement" panel, select the desired `Axis` (X, Y, or Z).
5. **Calculation:** Click the **Calculate distances** button.
6. **Results:** The `Internal` and `External` results will be displayed in the **Results** section.

<br>
