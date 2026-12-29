# SPDX-License-Identifier: GPL-3.0-or-later
bl_info = {
    "name": "Blender Asset Manager",
    "author": "Blender Asset Manager contributors",
    "version": (0, 1, 0),
    "blender": (4, 3, 0),
    "location": "3D View > Sidebar > Assets",
    "category": "Object",
    "description": "Tag selected objects and materials for the Asset Browser",
}

import bpy


def candidates(context, materials):
    seen = set()
    for obj in context.selected_objects:
        if obj.type in {'MESH', 'CURVE', 'SURFACE', 'FONT', 'META'}:
            yield obj, "Models"
        elif obj.type == 'LIGHT':
            yield obj, "Lighting"
        if materials:
            for slot in obj.material_slots:
                mat = slot.material
                if mat and mat not in seen:
                    seen.add(mat)
                    yield mat, "Materials"


class BAM_OT_prepare(bpy.types.Operator):
    bl_idname = "bam.prepare"
    bl_label = "Prepare Assets"
    bl_options = {'REGISTER', 'UNDO'}

    materials: bpy.props.BoolProperty(name="Include materials", default=True)
    previews: bpy.props.BoolProperty(name="Generate missing previews", default=True)
    extra: bpy.props.StringProperty(name="Project tag", maxlen=60)

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and bool(context.selected_objects)

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)

    def execute(self, context):
        count = skipped = queued = 0
        for item, category in candidates(context, self.materials):
            if item.library or item.override_library:
                skipped += 1
                continue
            try:
                if not item.asset_data:
                    item.asset_mark()
                for tag in (category, self.extra.strip()):
                    if tag and all(t.name != tag for t in item.asset_data.tags):
                        item.asset_data.tags.new(tag, skip_if_exists=True)
                count += 1
                if self.previews and (not item.preview or not item.preview.image_size[0]):
                    item.asset_generate_preview()
                    queued += 1
            except (RuntimeError, ValueError, TypeError) as error:
                self.report({'WARNING'}, f"{item.name}: {error}")
        self.report({'INFO'}, f"Prepared {count}, preview requests {queued}, linked skipped {skipped}")
        return {'FINISHED'}


class BAM_PT_assets(bpy.types.Panel):
    bl_label = "Blender Asset Manager"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Assets'

    def draw(self, context):
        layout = self.layout
        layout.label(text=f"Selected objects: {len(context.selected_objects)}")
        layout.operator("bam.prepare", icon='ASSET_MANAGER')
        layout.label(text="Wait for previews, then save.")
        layout.operator("wm.save_as_mainfile", text="Save As…", icon='FILE_TICK')


classes = (BAM_OT_prepare, BAM_PT_assets)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
