#!/bin/bash

for i in {9..12}; do
    n_file=$(printf "%02d" "$i")
    dirA="./11k_dataset/partition_${n_file}/mesh"
    dirB="./11k_dataset/partition_${n_file}"

    python blend_to_mesh.py --input $dirB

    for fileA in "$dirA"/*; do
        baseA=$(basename "$fileA" | cut -d. -f1)
        echo "$dirB/$baseA.blend"
        if [ -f "$dirB/$baseA.blend" ]; then
            rm "$dirB/$baseA.blend"
            echo "Removed $dirB/$baseA"
        fi
    done
done