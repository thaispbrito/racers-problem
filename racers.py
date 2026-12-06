def non_winners(races):
    #  winners: Can contain at most one winner per race, so at most n elements. 
    winners = set()
    # result: Can contain at most two non-winning drivers per race, so at most 2n elements.
    result = set()

    # Find all winners first:
    # Iterates through all n races.
    # Adds one winner per race to a set.
    # Set insertion is O(1) on average.
    # Time complexity: O(n)
    for race in races:
        winners.add(races[race][0])

    # Go over all the other racers to check the ones that never won:
    # Iterates through all n races.
    # For each race, checks the remaining drivers.
    # Each set membership check is O(1) on average.
    # Each result insertion is also O(1) on average.
    # Since there are only two additional drivers per race, this loop performs at most 2n iterations.            
    for race in races:
        for j in range(1, len(races[race])):
            if races[race][j] not in winners:
                result.add(races[race][j])

    return result

### Alternative implementation:
# def non_winners(races):
#     all_drivers = set()
#     winners = set()

#     for podium in races.values():
#         all_drivers.update(podium)
#         winners.add(podium[0])

#     return all_drivers - winners


# Both time and space complexity would be: O(n)+O(2n)=O(n)

# Time complexity: O(n), where n is the number of races.
# We iterate through the races twice. Since each race contains
# a fixed number of three drivers, both iterations are O(n).
# If that number was not fixed, it would be O(n * m), 
# where n is the number of races and m is the maximum number of drivers per race.
# Set insertion and membership checks are O(1) on average.

# Space complexity: O(n), where n is the number of races.
# The winners set stores at most n unique drivers, while the
# result set stores at most 2n unique drivers.
# Therefore, the auxiliary space complexity is O(n).
# If the number of drivers were not fixed, the space complexity would be O(n * m), 
# since the winners and result sets can collectively store up to O(n * m) unique drivers.

races_1 = {
    "Suzuka": ("Tsunoda", "Latifi", "Stroll"),
    "Mexico City": ("Pérez", "Hamilton", "Tsunoda"),
    "Silverstone": ("Hamilton", "Latifi", "Tsunoda")
}
assert non_winners(races_1) == {"Latifi", "Stroll"}

races_2 = {
    "Mexico City": ("Pérez", "Hamilton", "Tsunoda"),
}
assert non_winners(races_2) == {"Hamilton", "Tsunoda"}

races_3 = {
    "Monaco": ("Leclerc", "Verstappen", "Sainz"),
    "Barcelona": ("Sainz", "Verstappen", "Leclerc"),
    "Zandvoort": ("Verstappen", "Sainz", "Leclerc")
}
# If all drivers present in the dictionary won a race
# then the return value should be an empty set
assert non_winners(races_3) == set()

print("All tests passed! Discuss time/space complexity if time remains")