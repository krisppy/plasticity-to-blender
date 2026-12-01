bl_info = {
    "name": "Plasticity Bridge",
    "description": "Live WebSocket bridge between Plasticity CAD and Blender",
    "author": "Nick Kallen, User129863, Plasticity Bridge Contributors",
    "version": (2, 5, 0),
    "blender": (4, 2, 0),
    "location": "View3D > Sidebar > Plasticity",
    "category": "Object",
}

def get_version_string():
    return ".".join(str(v) for v in bl_info["version"])

import importlib
import bpy

_reloading = "cinema_ui" in locals()
if _reloading:
    importlib.reload(client)
    importlib.reload(handler)
else:
    from . import client, handler

handler_inst = handler.SceneHandler()
plasticity_client = client.PlasticityClient(handler_inst)
handler_inst.client = plasticity_client

if _reloading:
    importlib.reload(preferences)
    importlib.reload(operators)
    importlib.reload(updater)
    importlib.reload(cinema_ui)
    importlib.reload(ui)
else:
    from . import cinema_ui, operators, preferences, ui, updater


def select_similar(self, context):
    self.layout.operator(operators.SelectByFaceIDOperator.bl_idname)


def register():
    print("Registering Plasticity client")

    preferences.register()
    bpy.utils.register_class(ui.ConnectButton)
    bpy.utils.register_class(ui.DisconnectButton)
    bpy.utils.register_class(ui.ListButton)
    bpy.utils.register_class(ui.SubscribeAllButton)
    bpy.utils.register_class(ui.UnsubscribeAllButton)
    bpy.utils.register_class(ui.RefacetButton)
    bpy.utils.register_class(ui.SwitchToCardButton)
    bpy.utils.register_class(ui.PlasticityCardHostPanel)
    bpy.utils.register_class(ui.PlasticityPanel)
    bpy.utils.register_class(operators.SelectByFaceIDOperator)
    bpy.utils.register_class(operators.SelectByFaceIDEdgeOperator)
    bpy.utils.register_class(operators.AutoMarkEdgesOperator)
    bpy.utils.register_class(operators.MergeUVSeams)
    bpy.utils.register_class(operators.PaintPlasticityFacesOperator)

    bpy.types.VIEW3D_MT_edit_mesh_select_similar.append(select_similar)

    bpy.types.Scene.prop_plasticity_server = bpy.props.StringProperty(
        name="Server", default="localhost:8980")
    bpy.types.Scene.prop_plasticity_facet_tolerance = bpy.props.FloatProperty(
        name="Tolerance", default=0.005, min=0.0001, max=0.1, step=0.001, precision=6)
    bpy.types.Scene.prop_plasticity_facet_angle = bpy.props.FloatProperty(
        name="Angle", default=0.2, min=0.1, max=1.0)
    bpy.types.Scene.prop_plasticity_list_only_visible = bpy.props.BoolProperty(
        name="List only visible", default=False)
    bpy.types.Scene.prop_plasticity_facet_tri_or_ngon = bpy.props.EnumProperty(
        items=[
            ("TRI", "Tri", "Triangulated facets (max 3 sides)"),
            ("QUAD", "Quad", "Quad facets from Plasticity refaceter (max 4 sides)"),
            ("NGON", "Ngon", "N-gon facets (max 128 sides)"),
        ],
        name="Facet Type",
        default="QUAD",
    )
    bpy.types.Scene.prop_plasticity_preserve_quads = bpy.props.BoolProperty(
        name="Join Quads",
        description="Convert remaining CAD triangle pairs into quads while preserving custom normals and Face IDs",
        default=True,
    )
    bpy.types.Scene.prop_plasticity_ui_show_advanced_facet = bpy.props.BoolProperty(
        name="Advanced", default=True)
    bpy.types.Scene.prop_plasticity_facet_min_width = bpy.props.FloatProperty(
        name="Min Width", default=0.002, min=0, max=10, unit="LENGTH")
    bpy.types.Scene.prop_plasticity_facet_max_width = bpy.props.FloatProperty(
        name="Max Width", default=0.05, min=0, max=1000.0, step=0.01, soft_min=0.02, precision=6, unit="LENGTH")
    bpy.types.Scene.prop_plasticity_unit_scale = bpy.props.FloatProperty(
        name="Unit Scale", default=1.0, min=0.0001, max=1000.0)
    bpy.types.Scene.prop_plasticity_curve_chord_tolerance = bpy.props.FloatProperty(
        name="Edge chord tolerance", default=0.005, min=0.0001, step=0.01, max=1.0, precision=6)
    bpy.types.Scene.prop_plasticity_curve_angle_tolerance = bpy.props.FloatProperty(
        name="Edge Angle tolerance", default=0.2, min=0.1, max=1.0)
    bpy.types.Scene.prop_plasticity_surface_plane_tolerance = bpy.props.FloatProperty(
        name="Face plane tolerance", default=0.005, min=0.0001, step=0.01, max=1.0, precision=6)
    bpy.types.Scene.prop_plasticity_surface_angle_tolerance = bpy.props.FloatProperty(
        name="Face Angle tolerance", default=0.2, min=0.1, max=1.0)
    bpy.types.Scene.mark_seam = bpy.props.BoolProperty(name="Mark Seam")
    bpy.types.Scene.mark_sharp = bpy.props.BoolProperty(name="Mark Sharp")
    bpy.types.WindowManager.plasticity_busy = bpy.props.BoolProperty(
        name="Plasticity busy", default=False, options={'HIDDEN'})

    cinema_ui.register()

    def _auto_upd_enabled():
        addon = bpy.context.preferences.addons.get(__package__)
        return bool(addon and getattr(addon.preferences, "auto_check_updates", True))

    updater.schedule_startup_check(_auto_upd_enabled)
    print("Plasticity client registered")


def unregister():
    print("Unregistering Plasticity client")

    cinema_ui.unregister()
    bpy.utils.unregister_class(ui.PlasticityPanel)
    bpy.utils.unregister_class(ui.PlasticityCardHostPanel)
    bpy.utils.unregister_class(ui.SwitchToCardButton)
    bpy.utils.unregister_class(ui.DisconnectButton)
    bpy.utils.unregister_class(ui.ConnectButton)
    bpy.utils.unregister_class(ui.ListButton)
    bpy.utils.unregister_class(ui.SubscribeAllButton)
    bpy.utils.unregister_class(ui.UnsubscribeAllButton)
    bpy.utils.unregister_class(ui.RefacetButton)
    bpy.utils.unregister_class(operators.SelectByFaceIDOperator)
    bpy.utils.unregister_class(operators.SelectByFaceIDEdgeOperator)
    bpy.utils.unregister_class(operators.AutoMarkEdgesOperator)
    bpy.utils.unregister_class(operators.MergeUVSeams)
    bpy.utils.unregister_class(operators.PaintPlasticityFacesOperator)
    preferences.unregister()

    bpy.types.VIEW3D_MT_edit_mesh_select_similar.remove(select_similar)

    for prop in (
        "prop_plasticity_server",
        "prop_plasticity_facet_tolerance",
        "prop_plasticity_facet_angle",
        "prop_plasticity_facet_tri_or_ngon",
        "prop_plasticity_preserve_quads",
        "prop_plasticity_list_only_visible",
        "prop_plasticity_ui_show_advanced_facet",
        "prop_plasticity_facet_min_width",
        "prop_plasticity_facet_max_width",
        "prop_plasticity_unit_scale",
        "prop_plasticity_curve_chord_tolerance",
        "prop_plasticity_curve_angle_tolerance",
        "prop_plasticity_surface_plane_tolerance",
        "prop_plasticity_surface_angle_tolerance",
        "mark_seam",
        "mark_sharp",
    ):
        if hasattr(bpy.types.Scene, prop):
            delattr(bpy.types.Scene, prop)
    if hasattr(bpy.types.WindowManager, "plasticity_busy"):
        delattr(bpy.types.WindowManager, "plasticity_busy")


if __name__ == "__main__":
    register()
