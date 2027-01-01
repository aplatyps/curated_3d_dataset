import gc
import os
import bpy
import trimesh
import argparse
import pymeshlab

from PIL import Image
from pathlib import Path



def load_file(file_path):
    # Determine the file format and import the file
    if file_path.lower().endswith('.glb') or file_path.lower().endswith('.gltf'):
        bpy.ops.import_scene.gltf(filepath=file_path)
    elif file_path.lower().endswith('.dae') :
        bpy.ops.wm.collada_import(
            filepath=file_path, 
            auto_connect = True, 
            find_chains = True, 
            fix_orientation = True) 
    elif file_path.lower().endswith('.fbx'):
        bpy.ops.import_scene.fbx(filepath=file_path)
    elif file_path.lower().endswith('.blend'):
        bpy.ops.wm.open_mainfile(filepath=file_path)
    else:
        raise ValueError("Unsupported file format. Only .glb and .fbx are supported.")


def check_meshes_and_textures():
    mesh_count = 0
    meshes_with_textures = []

    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            mesh_count += 1
            if True: #has_texture(obj) or has_color_attributes(obj):
                meshes_with_textures.append(obj)
    
    return mesh_count, meshes_with_textures

def has_texture(obj):
    if obj.data.materials:
        for mat in obj.data.materials:
            if mat.node_tree:
                for node in mat.node_tree.nodes:
                    if node.type == 'TEX_IMAGE':
                        print("has uv texture")
                        return True
    return False

def has_color_attributes(obj):
    if obj.type == 'MESH':
        for mat in obj.data.materials:
            if mat.use_nodes:
                for node in mat.node_tree.nodes:
                    if isinstance(node, (bpy.types.ShaderNodeRGB, bpy.types.ShaderNodeVertexColor)):
                        print("has colour")
                        return True
    return False

def export_mesh_as_glb(obj, export_path):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(
        filepath=export_path, 
        use_selection=True,
        )


if __name__ == "__main__":   
    """
        sort objects and save as .glb
    """
    parser = argparse.ArgumentParser(description='Smoothen and decimate meshes.')
    parser.add_argument('-m', '--input_mesh', default='./119_12.glb', type=str, help='Path to mesh.')
    parser.add_argument('-o', '--output_path',  default='.', type=str, help='Path to save meshes.')
    parser.add_argument('-s', '--single', action='store_true', help='Whether to save as single mesh.')
    args = parser.parse_args()

    output_file_name = Path(args.input_mesh).stem

    bpy.ops.wm.read_factory_settings(use_empty=True)  # Reset to default scene
    load_file(args.input_mesh)

    bpy.ops.file.pack_all()

    if args.single:
        bpy.ops.object.select_all(action='SELECT')
        export_path = os.path.join(args.output_path, f'{output_file_name}.glb')
        bpy.ops.export_scene.gltf(filepath=export_path, export_format='GLB')
    else:
        mesh_count, meshes_with_textures = check_meshes_and_textures()

        for i, obj in enumerate(meshes_with_textures, start=1):
            export_path = os.path.join(args.output_path, f'{output_file_name}_{i}.glb')
            export_mesh_as_glb(obj, export_path)
            print(f"Exported {obj.name} to {export_path}")

        print(f"Total number of meshes: {mesh_count}")
        print(f"Number of meshes with textures: {len(meshes_with_textures)}")

    bpy.ops.outliner.orphans_purge()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    gc.collect()


    
