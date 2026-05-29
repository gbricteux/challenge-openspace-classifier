import random
from utils.table import Table

class Openspace:
    """
    Class that represents an open space and that contains a list of tables.
    """
    def __init__(self, number : int = 6):
        """
        Constructor that creates an openspace with a specific number of tables (in params).
        
        :param number: An int that gives the number of tables in the open space (6 by default).
        """
        self.tables = []
        for i in range(number):
            self.tables.append(Table())

    def organize(self, names : list[str]):
        """
        Method that assigns the people in the list in params randomly to seats at tables.
        
        :param names: A list of strings with the names of the people who will be assigned 
        to the tables of the open space.
        """
        number_of_tables = len(self.tables)
        for name in names:
            # create a list of numbers from 0 to the number of tables in a random order
            tableNumber = random.sample(range(0,number_of_tables),number_of_tables)
            for i in range(number_of_tables):
                if self.tables[tableNumber[i]].has_free_spots():
                    self.tables[tableNumber[i]].assign_seat(name)
                    break
                # if there is no more free seat at the last table
                if i == number_of_tables - 1:
                    print(f"no more seat for {name}")

    def display(self):
        """
        Method that displays the tables of the open space and their occupants.
        """
        print("Openspace :")
        for i, table in enumerate(self.tables):
            message = f"Table {i+1} ({len(table.seats)-table.left_capacity()}/{len(table.seats)}) : "
            for seat in table.seats:
                if not seat.is_free():
                    message += seat.occupant + " "
            print(message)

    def store(self, filename : str):
        """
        Method that stores the description of the open space in json format
        as tables with their occupants in a file (in params).
        
        :param filename: A string with the name of the file where the open space configuration 
        will be printed.
        """
        with open(filename, "w") as output_file:
            output_file.write("{\n")
            for i, table in enumerate(self.tables):
                output_file.write(f"  \"Table{i+1}\":\n  [\n")
                for j, seat in enumerate(table.seats):
                    output_file.write("    \""+seat.occupant+"\"")
                    if j < len(table.seats) - 1:
                        output_file.write(",")
                    output_file.write("\n")
                output_file.write("  ]")
                if i < len(self.tables) - 1:
                    output_file.write(",")
                output_file.write("\n")
            output_file.write("}")

    def __str__(self) -> str:
        """
        Method that returns a string representation of an open space.
        
        :return: A string with the open space description : OpenSpace(Table1,Table2,...).
        """
        message = "Openspace ("
        for table in self.tables:
            message += str(table) + ","
        message += ")"
        return message