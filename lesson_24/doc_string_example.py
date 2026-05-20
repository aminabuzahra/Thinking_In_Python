class newCalc:
    """
    Lara Says: This calculates the sum of two numbers
    """
    def add_numbers(self, a, b):
        """
        What does this function do?
            This function is to add numbers
        Parameters:
            a (int): first number
            b (int): second number
        Returns:
            number or string
        """
        return a + b

if __name__ == '__main__':
    c = newCalc()
    print(c.add_numbers(1, 2))
    print(c.add_numbers("mohammad", " ibrahim"))

