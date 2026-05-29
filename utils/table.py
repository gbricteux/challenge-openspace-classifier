class Seat:
    """
    Class that can contain an occupant.
    """
    def __init__(self, occupant : str = ""):
        """
        Constructor that creates a seat with an occupant name (in params) if the parameter is given, 
        or an empty seat otherwise.

        :param occupant: A string with the name of the occupant (empty string by default).
        """
        self.occupant = occupant
        
    def is_free(self) -> bool:
        """
        Method that returns if the seat is free.
        
        :return: A boolean that tells if the seat is free.
        """
        return self.occupant == ""
    
    def set_occupant(self, name : str):
        """
        Method that sets an occupant name (in params) to the seat if it is free.
        
        :param name: A string with the name of the occupant.
        """
        if self.is_free():
            self.occupant = name

    def remove_occupant(self) -> str:
        """
        Method that removes an occupant from the seat if it was occupied and returns its name.
        
        :return: A string with the name of the occupant that previously occupied the seat.
        If no occupant was removed, the returned string is empty.
        """
        if not self.is_free():
            occupant = self.occupant
            self.occupant = ""
            return occupant
        return ""
        
    def __repr__(self) -> str:
        """
        Method that returns a string representation of a seat.

        :return: A string with the seat description : Seat(name_of_occupant).
        """
        return f"Seat({self.occupant})"
        
    def __str__(self) -> str:
        """
        Method that returns a string representation of a seat.

        :return: A string with the seat description : Seat(name_of_occupant).
        """
        return f"Seat({self.occupant})"
    
class Table:
    """
    Class that represents a table and that contains a list of seats.
    """
    def __init__(self, capacity : int = 4):
        """
        Constructor that creates a table with a certain number of seats (in params).

        :param capacity: An int that indicates the number of seats at the table (4 by default).
        """
        self.seats = []
        for i in range(capacity):
            self.seats.append(Seat(""))

    def has_free_spots(self) -> bool:
        """
        Method that returns if there are free spots at the table.
        
        :return: A boolean that tells if there are free seats at the table."""
        for seat in self.seats:
            if seat.is_free():
                return True
        return False
    
    def assign_seat(self, name : str):
        """
        Method that assigns a seat at the table with the name (in params).
        
        :param name: A string with the name of the occupant.
        """
        for seat in self.seats:
            if seat.is_free():
                seat.set_occupant(name)
                return
        # if there is no free seat
        print(f"Table has no more free seat for {name}")

    def left_capacity(self) -> int:
        """
        Method that returns the number of free seats at the table.
        
        :return: An int that tells the number of free seats at the table.
        """
        num = 0
        for seat in self.seats:
            if seat.is_free():
                num += 1
        return num
    
    def __str__(self) -> str:
        """
        Method that returns a string representation of a table.

        :return: A string with the table description : Table(seat1,seat2,...).
        """
        string = "Table ("
        for seat in self.seats:
            string += str(seat) + ","
        string += ")"
        return string