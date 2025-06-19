# bl_info is required for Blender to recognize it as an addon
bl_info = {
    "name": "Object distance measurement",
    "author": "sebasxs",
    "version": (1, 2),
    "blender": (4, 0, 0),
    "location": "View3D > Sidebar > Measurement",
    "description": "Calculates the internal and external distance between two MESH objects.",
    "category": "Object",
}

import bpy
from mathutils import Vector

# Global properties to store settings and the results
def register_properties():
    bpy.types.Scene.measure_axis = bpy.props.EnumProperty(
        name="Axis",
        description="The axis on which to measure the distance",
        items=[('X', 'X', ''), ('Y', 'Y', ''), ('Z', 'Z', '')],
        default='X'
    )
    # Property for internal distance result
    bpy.types.Scene.measure_result_internal = bpy.props.StringProperty(
        name="Internal Result",
        description="The last internal distance result",
        default="-"
    )
    # Property for external distance result
    bpy.types.Scene.measure_result_external = bpy.props.StringProperty(
        name="External Result",
        description="The last external distance result",
        default="-"
    )

def unregister_properties():
    del bpy.types.Scene.measure_axis
    del bpy.types.Scene.measure_result_internal
    del bpy.types.Scene.measure_result_external

# Calculation logic
def get_axis_stats_from_bbox(obj, axis_index):
    if not obj: return None
    corners = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    return {
        "min": min(c[axis_index] for c in corners),
        "max": max(c[axis_index] for c in corners)
    }

def calculate_distances(context):
    axis_map = {'X': 0, 'Y': 1, 'Z': 2}
    axis_key = context.scene.measure_axis
    axis_index = axis_map[axis_key]
    
    selected_objects = [o for o in context.selected_objects if o.type == 'MESH']
    
    if len(selected_objects) != 2:
        error_msg = "Error: Select 2 MESH objects."
        context.scene.measure_result_internal = error_msg
        context.scene.measure_result_external = "" # Clear the second line on error
        return False

    obj_a, obj_b = selected_objects
    
    stats_a = get_axis_stats_from_bbox(obj_a, axis_index)
    stats_b = get_axis_stats_from_bbox(obj_b, axis_index)

    if not stats_a or not stats_b:
        error_msg = "Error reading bounding box."
        context.scene.measure_result_internal = error_msg
        context.scene.measure_result_external = ""
        return False
        
    stats_left, stats_right = (stats_a, stats_b) if stats_a["min"] < stats_b["min"] else (stats_b, stats_a)
    
    # Calculate both distances
    internal_dist = stats_right["min"] - stats_left["max"]
    external_dist = stats_right["max"] - stats_left["min"]
    
    # Store results in the scene properties
    context.scene.measure_result_internal = f"{internal_dist:.4f} m"
    context.scene.measure_result_external = f"{external_dist:.4f} m"
    return True

# The Operator/Button
class OBJECT_OT_measure_distances(bpy.types.Operator):
    """Calculate and display the internal and external distance"""
    bl_idname = "object.measure_distances"
    bl_label = "Calculate distances"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if calculate_distances(context):
            self.report({'INFO'}, "Measurement complete.")
        else:
            self.report({'ERROR'}, context.scene.measure_result_internal)
        return {'FINISHED'}

# UI Panel
class VIEW3D_PT_measure_panel(bpy.types.Panel):
    bl_label = "Distance measurement"
    bl_idname = "VIEW3D_PT_measure_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Measurement'

    def draw(self, context):
        layout = self.layout
        scene = context.scene

        layout.label(text="Settings:")
        layout.prop(scene, "measure_axis")
        
        layout.separator()
        
        layout.operator(OBJECT_OT_measure_distances.bl_idname)
        
        layout.separator()

        layout.label(text="Results:")
        box = layout.box()
        
        # Display Internal Distance
        row_internal = box.row()
        row_internal.label(text="Internal:")
        row_internal.label(text=scene.measure_result_internal)
        
        # Display External Distance
        row_external = box.row()
        row_external.label(text="External:")
        row_external.label(text=scene.measure_result_external)


# Registration and unregistration
classes = (
    OBJECT_OT_measure_distances,
    VIEW3D_PT_measure_panel,
)

def register():
    register_properties()
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    unregister_properties()
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    try:
        unregister()
    except Exception:
        pass
    register()