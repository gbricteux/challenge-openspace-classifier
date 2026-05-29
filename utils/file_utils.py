def read_names(file_name : str) -> list[str]:
    """
    Function that reads the names in a text file and returns a list of strings.

    :return: A list of strings with the names that are in the input file.
    """
    names = []
    with open(file_name, "r") as input:
        for line in input:
            names.append(line.strip())
    return names