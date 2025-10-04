import os

def dfs(start, graph):
    ...

def write_in_file(filename, data, mode="w+"):
    try:
        with open(filename, mode=mode) as f:
            f.write(f"{data}\n")

        return "Message: Succesfully Saved", 201
    
    except Exception as e:
        return f"Error: {e}", 401
def helper_function(currentDirectoryPath, curr_level, data, *, ignore_or_allow=None, fileExtentioins=None):
    if ignore_or_allow == "ignore" and fileExtentioins:
        print("Soon Add the functionality to ignore particular files with types in the given list like .md, .gitignore, etc.")
    elif ignore_or_allow == "allow" and fileExtentioins:
        print("Soon Add the functionality to only allow particular files with types in the given list like .py, .js, etc.")


    available_directories = {}
    try:
        for directory_or_files in os.listdir(currentDirectoryPath):
            path_to_file = os.path.join(currentDirectoryPath, directory_or_files)
            available_directories[path_to_file] = curr_level + 1

    except NotADirectoryError:
        with open(currentDirectoryPath, "r") as d:
            data += str(currentDirectoryPath) + ":-\n" + d.read() + "\n"

    return available_directories, data

def summarize(filepath=__file__, n_levels=1):
    desiredDirectoryPath = os.path.dirname(filepath)
    available_directories = {
        # path: level
        desiredDirectoryPath: 0
    }

    data = "{\n"

    while len(available_directories) > 0:
        id_path, id_level = available_directories.popitem()
        if id_level >= n_levels:
            continue

        new_dirs, data = helper_function(id_path, id_level, data)
        available_directories.update(new_dirs)
    

    # Check all levels until the limit of n_level is reached here is 1
    # Expand the search to 
    
    data += "\n}"
    return write_in_file("temp_summary_storage.txt", data, mode="w+")
