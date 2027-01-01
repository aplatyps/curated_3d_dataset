#!/bin/bash

dir=./objaverse/smithsonian


find $dir -type f \( -iname "*.fbx" -o -iname "*.glb" -o -iname "*.gltf" -o -iname "*.blend" -o -iname "*.DAE" \) | while read -r file; do
    python object_sorter.py --input_mesh "$file" --output_path "smi/${file%/*}" --single
done


# --single
#find $dir -type f ! -name '*.glb' -delete


