"""
Jose Lagunas
CSE 163 AD
This file has the purpose of testing video_games.py by showing the dataframes
and statistic summaries for the plots created.
"""

import cleanup
import video_games


def main():
    score_data, sales_data, genre_data, series_data = cleanup.read_files()
    video_games.sales_vs_scores(score_data, sales_data, True)
    video_games.genre_entries(genre_data, True)
    video_games.genre_sales(genre_data, True)
    video_games.ip_vs_franchise(series_data, sales_data, True)


if __name__ == '__main__':
    main()
