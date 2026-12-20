from basketball_reference_web_scraper import client
stats = client.players_advanced_season_totals(season_end_year=2023)
print(stats[:2])
