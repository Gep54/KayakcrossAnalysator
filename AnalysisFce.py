import itertools

import pandas as pd


def analyse_position(dfToAnalyse, racer: int, display=True):
    """
    Analyse how often a racer starting in 'racer' position (2, 3, or 4)
    reaches contention (in top 2) or wins (1st place),
    depending on the choices of first N racers.

    Args:
        :param dfToAnalyse: must contain columns 'Choices' and 'Results', source data
        :param racer: which racer to analyse (2, 3, or 4)
        :param display: print the results or simply return them in df format

    Returns:
        dict with counts for each choice

    """
    if racer not in [2, 3, 4]:
        raise ValueError("racer must be 2, 3, or 4")

    # Number of choice slots to consider
    slots = racer - 1  # 2nd->2, 3rd->3, 4th->4
    # Generate all possible choice patterns starting with F
    options = ['F', 'S']
    choice_patterns = []

    def build_patterns(prefix, depth):
        if depth == 0:
            choice_patterns.append(";".join(prefix))
            return
        for opt in options:
            build_patterns(prefix + [opt], depth - 1)

    build_patterns(['F'], slots)

    # Generate permutations of racers
    all_perms = list(itertools.permutations([1, 2, 3, 4]))

    # Conditions for contention (top2) and first place
    toFirst = [';'.join(map(str, p)) for p in all_perms if p.index(racer) == 0]
    toContention = [';'.join(map(str, p)) for p in all_perms if p.index(racer) < 2]

    results = {}

    for choice in choice_patterns:
        total = 0
        contention = 0
        firstplace = 0

        for _, heat in dfToAnalyse.iterrows():
            # Compare only the relevant length of the choice string
            if heat['Choices'][:len(choice)] == choice:
                total += 1
                if heat['Results'] in toContention:
                    contention += 1
                if heat['Results'] in toFirst:
                    firstplace += 1

        results[choice] = {
            "total": total,
            "contention": contention,
            "firstplace": firstplace
        }

    # Display nicely
    if display:
        print(f"\n=== Analysis for Racer {racer} ===")
        for choice, data in results.items():
            if data["total"] > 0:
                print(f"{choice}: Chosen {data['total']}x | contention {data['contention']} | first {data['firstplace']}")
            else:
                print(f"{choice}: never chosen")

    return results
