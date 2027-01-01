import argparse
import bpy
import os
import gc

parser = argparse.ArgumentParser()
parser.add_argument("--input", type=str, default="./data", help="Path to the input data",)
args = parser.parse_args()
    

input_path = args.input
file_list = sorted([
    f for f in os.listdir(input_path) 
        if (f.endswith(".obj") 
            or f.endswith(".blend")
            or f.endswith(".glb") 
            or f.endswith(".fbx"))
    ])
output_path = f"{input_path}/mesh/"
if not os.path.exists(output_path):
    os.makedirs(output_path)

#bpy.context.scene.render.engine = 'CYCLES'

for i, filename in enumerate(file_list):
    try:
        print("\n\nStart\n\n")
        # Open file
        if filename.endswith(".obj"):
            bpy.ops.wm.obj_import(filepath=f"{input_path}/{filename}")
        elif filename.endswith(".glb"):
            bpy.ops.import_scene.gltf(filepath=f"{input_path}/{filename}", merge_vertices=True)
        elif filename.endswith(".fbx"):
            bpy.ops.import_scene.fbx(filepath=f"{input_path}/{filename}")
        elif  filename.endswith(".blend"):
            bpy.ops.wm.open_mainfile(filepath=f"{input_path}/{filename}")
        else:
            raise ValueError(f"Blender unsupported file type: {filename}")
        
        output_filename = os.path.splitext(os.path.basename(filename))[0]

        '''bpy.context.view_layer.objects.active = bpy.data.objects[obj.name]
        bpy.data.objects[obj.name].select_set(True)
        bpy.ops.object.mode_set(mode='OBJECT')
        bpy.context.active_object
        bpy.data.objects.select_set(False)'''


        bpy.ops.export_scene.gltf(
            filepath=os.path.join(output_path, output_filename + ".glb"),
            export_format='GLB',  # 'GLTF_EMBEDDED', 'GLTF_SEPARATE', 'GLB'
            export_animations=False,  # Include animations
            export_texcoords=True,
            export_original_specular=True,
            export_normals=True,
            export_keep_originals=False, # May lead to unexpected results when more than 1 pbr textures are exported when true
            export_yup=True,  # Convert Z-up to Y-up
            )
        
        print("Export Done\n\n")
    except:
        print(f"Issues found with {filename}\n\n")
        file_path = f"{output_path}/error.txt"

        with open(file_path, 'a') as file:
            file.write(filename+'\n')

    
    bpy.ops.object.delete()
    bpy.ops.outliner.orphans_purge(do_recursive=True)
    bpy.ops.ptcache.free_bake_all()
    gc.collect()

