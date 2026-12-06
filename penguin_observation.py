# penguin_observation.py
# Benjamin Watson
# 12/06/2026
# Derived class representing a detailed penguin observation

from penguin import Penguin


# PenguinObservation inherits from Penguin and adds bill measurements
class PenguinObservation(Penguin):
    def __init__(self, sample_number, species, \
                 body_mass, bill_length, bill_depth):
        # call the base class constructor for the inherited attributes
        Penguin.__init__(self, sample_number, species, body_mass)

        # store the additional attributes of the derived class
        self.bill_length = bill_length
        self.bill_depth = bill_depth

    def display_info(self):
        # override the base class method, reusing its output
        Penguin.display_info(self)

        # display the additional bill measurements
        print(f"Bill length: {self.bill_length:.1f} mm")
        print(f"Bill depth: {self.bill_depth:.1f} mm")
