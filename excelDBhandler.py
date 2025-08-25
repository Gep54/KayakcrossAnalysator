import pandas as pd
import numpy as np
import random
import itertools


def generateChoiceCombinations():
    # Racer 1 always "F" (they define the reference gate)
    # Generate all combinations for 3 other racers
    patterns = list(itertools.product(['F', 'S'], repeat=3))
    # Add the first racer's always-F choice to each pattern
    full_patterns = [['F'] + list(p) for p in patterns]
    pattern_dict = {i: pattern for i, pattern in enumerate(full_patterns)}
    pattern_to_index = {tuple(v): k for k, v in pattern_dict.items()}
    return pattern_to_index

def descriptionToDF():
    descriptionToNumbersdf = pd.read_excel("descriptionToNumbers.ods")
    descriptionToNumbersDictionary = {row[0]: [row[1], row[2]] for row in
                                      descriptionToNumbersdf.itertuples(index=False)}
    # %%
    descriptionToNumbersDictionary['All Same up no pass'] = ['F;F;F;F', '1;2;3;4']
    descriptionToNumbersDictionary['All same up no pass'] = ['F;F;F;F', '1;2;3;4']
    return descriptionToNumbersDictionary

def load_excel_sheet(filename):
    return pd.read_excel(filename)

def filter_races(df, race_id=None, heat_id=None, gate_id=None):
    """
    Filter a DataFrame based on RaceID, HeatID, and GateID.

    Args:
        df (pd.DataFrame): the full dataframe
        race_id (int or list, optional): single or multiple RaceID(s) to select
        heat_id (int or list, optional): single or multiple HeatID(s) to select
        gate_id (int or list, optional): single or multiple GateID(s) to select

    Returns:
        pd.DataFrame: filtered dataframe
    """
    filtered_df = df.copy()

    if race_id is not None:
        if isinstance(race_id, list):
            filtered_df = filtered_df[filtered_df['Race ID'].isin(race_id)]
        else:
            filtered_df = filtered_df[filtered_df['Race ID'] == race_id]

    if heat_id is not None:
        if isinstance(heat_id, list):
            filtered_df = filtered_df[filtered_df['Heat ID'].isin(heat_id)]
        else:
            filtered_df = filtered_df[filtered_df['Heat ID'] == heat_id]

    if gate_id is not None:
        if isinstance(gate_id, list):
            filtered_df = filtered_df[filtered_df['Gate ID'].isin(gate_id)]
        else:
            filtered_df = filtered_df[filtered_df['Gate ID'] == gate_id]

    return filtered_df
