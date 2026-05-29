from utils.openspace import Openspace
from utils.file_utils import read_names

def main():
    input_file = "new_colleagues.txt"
    output_file = "output.txt"

    # load the names of the openspace occupants
    new_colleagues = read_names(input_file)

    # create the open space
    openspace = Openspace()

    # launches the organizer with the names of the colleagues
    openspace.organize(new_colleagues)

    # display the results in the terminal
    openspace.display()

    # store the openspace configuration in output file
    openspace.store(output_file)

if __name__ == "__main__":
    main()