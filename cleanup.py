"""
Jose Lagunas
CSE 163 AD
This file has the purpose of providing pandas dataframes and filtering some
through including only some columns for some dataframes and changing some
of the values in a column for a dataframe.
"""

import pandas as pd


def read_files() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame,
                          pd.DataFrame]:
    """
    This function has the purpose of reading in CSV files and turning them
    into pandas dataframes. It also filters some of the dataframes and then
    returns the four dataframes.
    """
    score_data = pd.read_csv("data/games.csv")
    sales_data = pd.read_csv("data/Video_Games.csv")
    final_series = pd.read_csv("data/video_games (2).csv")
    final_genre = sales_data.copy()

    filter_missing = score_data[score_data["metascore"] != "tbd"]
    fixed_names = changing_name(sales_data)
    final_score = filter_missing[["name", "platform", "metascore"]].copy()
    final_sales = fixed_names[["Name", "Platform", "Global_Sales"]].copy()

    return final_score, final_sales, final_genre, final_series


def changing_name(data: pd.DataFrame) -> pd.DataFrame:
    """
    Takes in a pandas dataframe and changes the names of a row value for the
    platform column into a variation and returns the adjusted dataframe.
    """
    data["Platform"] = data["Platform"].replace("XOne", "Xbox One")
    data["Platform"] = data["Platform"].replace("PS4", "PlayStation 4")
    data["Platform"] = data["Platform"].replace("X360", "Xbox 360")
    data["Platform"] = data["Platform"].replace("PS3", "PlayStation 3")
    data["Platform"] = data["Platform"].replace("PS2", "PlayStation 2")
    data["Platform"] = data["Platform"].replace("PS", "PlayStation")
    data["Platform"] = data["Platform"].replace("N64", "Nintendo 64")
    data["Platform"] = data["Platform"].replace("WiiU", "Wii U")
    data["Platform"] = data["Platform"].replace("PSV", "PlayStation Vita")
    data["Platform"] = data["Platform"].replace("GC", "GameCube")
    data["Platform"] = data["Platform"].replace("DC", "Dreamcast")
    data["Platform"] = data["Platform"].replace("XB", "Xbox")
    data["Platform"] = data["Platform"].replace("GBA", "Game Boy Advance")
    return data
