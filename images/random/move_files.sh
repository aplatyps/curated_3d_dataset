#!/bin/bash

# Set the path to the text file and the destination directory
file_list="./objaverse/all_notin_bsobjaverse.txt"
destination_dir="./images/all_notin_bsobjaverse"

# Create the destination directory if it doesn't exist
mkdir -p "$destination_dir"

# Loop through each line in the text file
while IFS= read -r file; do
    # Check if the file exists in the current directory
    if [ -e "$file.png" ]; then
        # Move the file to the destination directory
        mv "$file.png" "$destination_dir"
        echo "Moved: $file"
    fi
done < "$file_list"
