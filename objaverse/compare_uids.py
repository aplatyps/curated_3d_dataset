def read_file_lines(file_path):
    with open(file_path, 'r') as file:
        return set(file.readlines())
    
def save_lines_to_file(lines, output_file):
    with open(output_file, 'w') as file:
        file.writelines(lines)

def compare_files(file1, file2):
    lines1 = read_file_lines(file1)
    lines2 = read_file_lines(file2)
    
    unique_to_file1 = lines1 - lines2
    unique_to_file2 = lines2 - lines1
    common_lines = lines1 & lines2

    for line in unique_to_file1:
        print(line, end='')
    print(f"{len(unique_to_file2)} uids not in {file1}")
    print(f"{len(unique_to_file1)} uids not in {file2}")
    print(f"{len(common_lines)} uids in both files")

    return unique_to_file1#common_lines
    

if __name__ == "__main__":
    file1 = './objaverse/union_selected_good_uids.txt'
    file2 = './objaverse/bs_objarverse/382k_uid_bsobjaverse.txt'
    

    uids = compare_files(file1, file2)

    output = './objaverse/union_selected_good_notin_bsobjaverse_new.txt'
    save_lines_to_file(uids, output)





