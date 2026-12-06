# penguin_stats.py
# Benjamin Watson
# 11/23/2026
# Functions for calculating and classifying penguin statistics


# calculate what percentage a count represents of a total
def calculate_percentage(count, total):
    # return a count as a percentage of a total
    return count / total * 100


# classify a species percentage as a small, medium, or large group
def classify_species(percent):
    # return the size category for a species percentage
    if percent < 25:
        return "small"
    elif (percent >= 25) and (percent < 40):
        return "medium"
    else:
        return "large"


# describe a species as the largest, smallest, or middle-sized group
def get_position_description(selected_species, largest_species,
                             smallest_species):
    # return whether a species is the largest, smallest, or middle-sized
    if selected_species == largest_species:
        return "largest"
    elif selected_species == smallest_species:
        return "smallest"
    else:
        return "middle-sized"
