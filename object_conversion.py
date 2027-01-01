import gc
import os
import bpy
import trimesh
import argparse
import pymeshlab

from PIL import Image
from pathlib import Path 

    

if __name__ == "__main__":
    
    """
        sort objects and save as .glb
    """
    parser = argparse.ArgumentParser(description='Smoothen and decimate meshes.')
    parser.add_argument('-m', '--input_mesh', default='./119.glb', type=str, help='Path to mesh.')
    parser.add_argument('-o', '--output_path',  default='.', type=str, help='Path to save LOD meshes.')
    args = parser.parse_args()

    error_file = "bad_objects.txt"
    more_than_single_object_t = "multiple_textured_objects_textured.txt"
    more_than_single_object_u = "multiple_textured_objects_untextured.txt"
    good_mesh_file = "single_textured_objects.txt"

    # check for valid file path and file type
    os.makedirs(args.output_path, exist_ok=True)
    assert os.path.exists(args.input_mesh), f"Mesh file does not exist: {args.input_mesh}"
    file_types = ['3ds', 'blend', 'dae', 'fbx', 'gltf', 'glb', 'obj', 'off', 'ply', 'pts', 'stl']
    output_file_name = Path(args.input_mesh).stem
    input_file_type = os.path.splitext(args.input_mesh)[1].lower()[1:]
    assert input_file_type in file_types, f"File is not a 3D file: {input_file_type} {args.input_mesh}"
    if  input_file_type == 'obj':
        print("\nWarning: Please make sure the corresponding .obj .mtl .png files are in the same directory for the texture to be able to load. Ignore if the files are already in the same directory.\n")

    # load mesh
    init_ms = pymeshlab.MeshSet()
    init_ms.load_new_mesh(args.input_mesh)
    init_ms.print_status()
    cmesh = init_ms.current_mesh()

    textured = False
    try:
        uvs=cmesh.vertex_tex_coord_matrix()
    except:
        try:
            cmesh.apply_filter('compute_texcoord_transfer_wedge_to_vertex')
            cmesh = cmesh.current_mesh()
            uvs=cmesh.vertex_tex_coord_matrix()
        except:
            print(f"{args.input_mesh} file contains no texture.")
    else:
        textured = True

    '''single_mesh = False
    if len(init_ms) == 0:
        print(f"{args.input_mesh} file contains no mesh.")
        with open(error_file, 'a') as file:
            file.write(f"{args.input_mesh}\n")
    elif len(init_ms) != 1:
        print(f"{args.input_mesh} file contains {len(init_ms)} meshes.")
        for i, mesh in enumerate(init_ms):
            init_ms.set_current_mesh(i)
            init_ms.save_current_mesh(os.path.join(args.output_path, f'{output_file_name}_{i}.obj'))
        if textured:
            with open(more_than_single_object_t, 'a') as file:
                file.write(f"{args.input_mesh}\n")
        else:
            with open(more_than_single_object_u, 'a') as file:
                file.write(f"{args.input_mesh}\n")
    else:
        single_mesh = True'''
    single_mesh = True
    
    if single_mesh and textured:
        output = args.input_mesh
        if input_file_type != "glb":
            tex_image = ""
            material = trimesh.visual.material.PBRMaterial(
                baseColorFactor=[1.0, 1.0, 1.0, 1.0],
                baseColorTexture=tex_image, 
                doubleSided=False,
                normalTexture={"index": 1, "scale": 1.0},
                occlusionTexture={"index": 2, "strength": 0.0},
                metallicFactor=0.0,
                roughnessFactor=0.0,
                metallicRoughnessTexture={"index": 3},
                #emissiveFactor=[.5, .5, 0.5],
                #emissiveTexture={"index": 4},
            )
            visual = trimesh.visual.TextureVisuals(
                uv=uvs,
                image=tex_image,
                material=material,
            )
            mesh = trimesh.Trimesh(
                vertices=cmesh.vertex_matrix(), faces=cmesh.face_matrix(), visual=visual
            )
            output = os.path.join(args.output_path, f'{output_file_name}.glb')
            mesh.export(output)

        with open(good_mesh_file, 'a') as file:
            file.write(f"output\n")
