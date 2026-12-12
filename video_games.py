"""
Jose Lagunas
CSE 163 AD
This file has the purpose of comparing the sales and scores of video games
through a scatter plot, displays the number of entries in a genre through a
bar plot, displays the total global sales for a genre through a bar plot, and
creates bar plots for new IPs and franchise entries and their sales while also
performing a u-test and a t-test on them and prints their results.
"""

import cleanup

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy import stats


sns.set_theme()


def sales_vs_scores(data1: pd.DataFrame, data2: pd.DataFrame,
                    test: bool) -> None:
    """
    Takes in two dataframes where one consists of video games sales data and
    the other contains metacritic score data for video games. The dataframes
    are merged and a scatter plot is created where the x-axis is the
    metacritic score and the y-axis is the global sales in millions. If
    testing is true, the dataframe after the data has been sorted is printed.
    """
    combined = data1.merge(data2, left_on=["name", "platform"],
                           right_on=["Name", "Platform"], how="inner")
    filter_data = combined[["Platform", "metascore", "Global_Sales"]]
    sorted_data = filter_data.sort_values(by="metascore")

    if test:
        print(sorted_data)
        print()

    plot = sns.relplot(data=sorted_data, x="metascore", y="Global_Sales",
                       kind="scatter", hue="Platform", height=5.5, aspect=1.2)
    plot.set(xlim=(0, 100))
    plot.set(xticks=range(0, 101, 10))
    plt.title("Global Sales vs. Metacritic Score")
    plt.xlabel("Metacritic Score")
    plt.ylabel("Global Sales (millions)")
    plt.savefig("visuals/score_sales.png", bbox_inches='tight')


def genre_entries(data: pd.DataFrame, test: bool) -> None:
    """
    Takes in a pandas dataframe containing data about video games and their
    genre. It creates a bar plot where the x-axis consists of genres from the
    dataframe and the y-axis is the number of entries in a genre. If testing
    is true, the genre entries are printed.
    """
    grouped = data.groupby("Genre").count()

    if test:
        print("Genre Count")
        print(grouped["Name"])
        print()

    sns.catplot(data=grouped, x="Genre", y="Name",
                kind="bar", height=4, aspect=2.75)
    plt.title("Entries per Genres")
    plt.xlabel("Genre")
    plt.ylabel("Entries")
    plt.savefig("visuals/genre_entries.png", bbox_inches='tight')


def genre_sales(data: pd.DataFrame, test: bool) -> None:
    """
    Takes in a pandas dataframe containing data about video games including
    their genre and global sales. It creates a bar plot where the x-axis
    consists of genres from the dataframe and the y-axis is the total global
    sales a genre has sold in millions. If testing is true, the genre sales
    is printed.
    """
    grouped = data.groupby("Genre").sum()

    if test:
        print("Genre Sales")
        print(grouped["Global_Sales"])
        print()

    sns.catplot(data=grouped, x="Genre", y="Global_Sales",
                kind="bar", height=4, aspect=2.75)
    plt.title("Global Sales vs Genres")
    plt.xlabel("Genre")
    plt.ylabel("Global Sales (millions)")
    plt.savefig("visuals/genre_sales.png", bbox_inches='tight')


def ip_vs_franchise(data1: pd.DataFrame, data2: pd.DataFrame,
                    test: bool) -> None:
    """
    This function takes in two dataframes where one dataframe contains data
    about video games and their series and the other dataframe contains data
    about video games and their sales. This function merges the dataframes
    into two seperate ones where one had games part of a franchise and the
    other contains games that are new IPs. It performs a t-test and a u-test
    on both the dataframes and prints their results. It also creates box plots
    for new IPs and franchise entries and their global sales. If testing is
    true, the statistics summary is printed for franchise entries and new IPs.
    """
    ip_data = data1[data1["Series"].isna()]
    full_data = data1.dropna(subset=["Series"])
    combined_ip = ip_data.merge(data2, left_on="Game", right_on="Name",
                                how="inner")["Global_Sales"]
    combined_full = full_data.merge(data2, left_on="Game", right_on="Name",
                                    how="inner")["Global_Sales"]

    t_stat, p_value1 = stats.ttest_ind(combined_full, combined_ip,
                                       equal_var=False)
    u_stat, p_value2 = stats.mannwhitneyu(combined_full, combined_ip,
                                          alternative="two-sided")
    print("T-Stat:" + str(t_stat))
    print("T-Test P-Value:" + str(p_value1))
    print("U-Stat:" + str(u_stat))
    print("U-Test P-Value" + str(p_value2) + "\n")

    fig, ax = plt.subplots()
    ax.boxplot([combined_ip, combined_full], positions=[1, 2], widths=0.5,
               showfliers=False, patch_artist=True,
               boxprops=dict(facecolor="skyblue"),
               medianprops=dict(color="black", linewidth=1))
    plt.title("New IPs vs Franchise Entries")
    ax.set_xticklabels(["New IPs", "Franchise Entries"])
    plt.ylabel("Global Sales (million)")
    plt.savefig("visuals/ip_vs_franchise.png", bbox_inches="tight")

    if test:
        print("Franchise Entries Statistics Summary")
        print(combined_full.describe())
        print()
        print("New IPs Statistics Summary")
        print(combined_ip.describe())


def main():
    score_data, sales_data, genre_data, series_data = cleanup.read_files()

    sales_vs_scores(score_data, sales_data, False)
    genre_entries(genre_data, False)
    genre_sales(genre_data, False)
    ip_vs_franchise(series_data, sales_data, False)


if __name__ == '__main__':
    main()
