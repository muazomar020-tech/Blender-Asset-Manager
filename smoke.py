import bpy
import sys
import tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import asset_manager

asset_manager.register()
bpy.ops.object.select_all(action='SELECT')
for _ in range(2):
    assert bpy.ops.bam.prepare(extra="Studio", previews=False) == {'FINISHED'}
with tempfile.TemporaryDirectory() as folder:
    file = str(Path(folder) / "test.blend")
    bpy.ops.wm.save_as_mainfile(filepath=file)
    bpy.ops.wm.open_mainfile(filepath=file)
    objects = bpy.data.objects
    assert not objects['Camera'].asset_data
    for item, tag in [(objects['Cube'], 'Models'), (objects['Light'], 'Lighting'),
                      (objects['Cube'].active_material, 'Materials')]:
        assert sorted(t.name for t in item.asset_data.tags) == sorted([tag, 'Studio'])
asset_manager.unregister()
print("PASS")
