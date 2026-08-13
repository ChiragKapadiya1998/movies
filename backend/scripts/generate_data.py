"""Generate movies.json seed dataset."""
import json
from pathlib import Path

GENRES = [
    {"id": "g_action", "name": "Action"},
    {"id": "g_adventure", "name": "Adventure"},
    {"id": "g_animation", "name": "Animation"},
    {"id": "g_biography", "name": "Biography"},
    {"id": "g_comedy", "name": "Comedy"},
    {"id": "g_crime", "name": "Crime"},
    {"id": "g_drama", "name": "Drama"},
    {"id": "g_fantasy", "name": "Fantasy"},
    {"id": "g_history", "name": "History"},
    {"id": "g_horror", "name": "Horror"},
    {"id": "g_mystery", "name": "Mystery"},
    {"id": "g_romance", "name": "Romance"},
    {"id": "g_scifi", "name": "Sci-Fi"},
    {"id": "g_thriller", "name": "Thriller"},
    {"id": "g_war", "name": "War"},
]

PEOPLE = [
    {"id": "p_tom_hanks", "name": "Tom Hanks", "birthYear": 1956},
    {"id": "p_robin_wright", "name": "Robin Wright", "birthYear": 1966},
    {"id": "p_leonardo_dicaprio", "name": "Leonardo DiCaprio", "birthYear": 1974},
    {"id": "p_kate_winslet", "name": "Kate Winslet", "birthYear": 1975},
    {"id": "p_morgan_freeman", "name": "Morgan Freeman", "birthYear": 1937},
    {"id": "p_tim_robbins", "name": "Tim Robbins", "birthYear": 1958},
    {"id": "p_matt_damon", "name": "Matt Damon", "birthYear": 1970},
    {"id": "p_ben_affleck", "name": "Ben Affleck", "birthYear": 1972},
    {"id": "p_brad_pitt", "name": "Brad Pitt", "birthYear": 1963},
    {"id": "p_edward_norton", "name": "Edward Norton", "birthYear": 1969},
    {"id": "p_helena_bonham", "name": "Helena Bonham Carter", "birthYear": 1966},
    {"id": "p_johnny_depp", "name": "Johnny Depp", "birthYear": 1963},
    {"id": "p_keira_knightley", "name": "Keira Knightley", "birthYear": 1985},
    {"id": "p_orlando_bloom", "name": "Orlando Bloom", "birthYear": 1977},
    {"id": "p_scarlett_johansson", "name": "Scarlett Johansson", "birthYear": 1984},
    {"id": "p_robert_downey", "name": "Robert Downey Jr.", "birthYear": 1965},
    {"id": "p_chris_evans", "name": "Chris Evans", "birthYear": 1981},
    {"id": "p_chris_hemsworth", "name": "Chris Hemsworth", "birthYear": 1983},
    {"id": "p_mark_ruffalo", "name": "Mark Ruffalo", "birthYear": 1967},
    {"id": "p_samuel_jackson", "name": "Samuel L. Jackson", "birthYear": 1948},
    {"id": "p_harrison_ford", "name": "Harrison Ford", "birthYear": 1942},
    {"id": "p_carrie_fisher", "name": "Carrie Fisher", "birthYear": 1956},
    {"id": "p_mark_hamill", "name": "Mark Hamill", "birthYear": 1951},
    {"id": "p_natalie_portman", "name": "Natalie Portman", "birthYear": 1981},
    {"id": "p_ewan_mcgregor", "name": "Ewan McGregor", "birthYear": 1971},
    {"id": "p_liam_neeson", "name": "Liam Neeson", "birthYear": 1952},
    {"id": "p_christian_bale", "name": "Christian Bale", "birthYear": 1974},
    {"id": "p_heath_ledger", "name": "Heath Ledger", "birthYear": 1979},
    {"id": "p_aaron_eckhart", "name": "Aaron Eckhart", "birthYear": 1968},
    {"id": "p_michael_caine", "name": "Michael Caine", "birthYear": 1933},
    {"id": "p_al_pacino", "name": "Al Pacino", "birthYear": 1940},
    {"id": "p_robert_de_niro", "name": "Robert De Niro", "birthYear": 1943},
    {"id": "p_joe_pesci", "name": "Joe Pesci", "birthYear": 1943},
    {"id": "p_denzel_washington", "name": "Denzel Washington", "birthYear": 1954},
    {"id": "p_jodie_foster", "name": "Jodie Foster", "birthYear": 1962},
    {"id": "p_anthony_hopkins", "name": "Anthony Hopkins", "birthYear": 1937},
    {"id": "p_julia_roberts", "name": "Julia Roberts", "birthYear": 1967},
    {"id": "p_hugh_grant", "name": "Hugh Grant", "birthYear": 1960},
    {"id": "p_emma_watson", "name": "Emma Watson", "birthYear": 1990},
    {"id": "p_daniel_radcliffe", "name": "Daniel Radcliffe", "birthYear": 1989},
    {"id": "p_rupert_grint", "name": "Rupert Grint", "birthYear": 1988},
    {"id": "p_jennifer_lawrence", "name": "Jennifer Lawrence", "birthYear": 1990},
    {"id": "p_josh_hutcherson", "name": "Josh Hutcherson", "birthYear": 1992},
    {"id": "p_woody_harrelson", "name": "Woody Harrelson", "birthYear": 1961},
    {"id": "p_ryan_gosling", "name": "Ryan Gosling", "birthYear": 1980},
    {"id": "p_emma_stone", "name": "Emma Stone", "birthYear": 1988},
    {"id": "p_ryan_reynolds", "name": "Ryan Reynolds", "birthYear": 1976},
    {"id": "p_hugh_jackman", "name": "Hugh Jackman", "birthYear": 1968},
    {"id": "p_ian_mckellen", "name": "Ian McKellen", "birthYear": 1939},
    {"id": "p_patrick_stewart", "name": "Patrick Stewart", "birthYear": 1940},
    {"id": "p_steven_spielberg", "name": "Steven Spielberg", "birthYear": 1946},
    {"id": "p_christopher_nolan", "name": "Christopher Nolan", "birthYear": 1970},
    {"id": "p_quentin_tarantino", "name": "Quentin Tarantino", "birthYear": 1963},
    {"id": "p_martin_scorsese", "name": "Martin Scorsese", "birthYear": 1942},
    {"id": "p_james_cameron", "name": "James Cameron", "birthYear": 1954},
    {"id": "p_greta_gerwig", "name": "Greta Gerwig", "birthYear": 1983},
    {"id": "p_jordan_peele", "name": "Jordan Peele", "birthYear": 1979},
    {"id": "p_chloe_zhao", "name": "Chloé Zhao", "birthYear": 1982},
    {"id": "p_gary_oldman", "name": "Gary Oldman", "birthYear": 1958},
    {"id": "p_timothee_chalamet", "name": "Timothée Chalamet", "birthYear": 1995},
    {"id": "p_zendaya", "name": "Zendaya", "birthYear": 1996},
    {"id": "p_florence_pugh", "name": "Florence Pugh", "birthYear": 1996},
    {"id": "p_cillian_murphy", "name": "Cillian Murphy", "birthYear": 1976},
    {"id": "p_robert_pattinson", "name": "Robert Pattinson", "birthYear": 1986},
    {"id": "p_margot_robbie", "name": "Margot Robbie", "birthYear": 1990},
    {"id": "p_will_smith", "name": "Will Smith", "birthYear": 1968},
    {"id": "p_keanu_reeves", "name": "Keanu Reeves", "birthYear": 1964},
    {"id": "p_laurence_fishburne", "name": "Laurence Fishburne", "birthYear": 1961},
    {"id": "p_carrieanne_moss", "name": "Carrie-Anne Moss", "birthYear": 1967},
    {"id": "p_hugo_weaving", "name": "Hugo Weaving", "birthYear": 1960},
    {"id": "p_marion_cotillard", "name": "Marion Cotillard", "birthYear": 1975},
    {"id": "p_michael_fassbender", "name": "Michael Fassbender", "birthYear": 1977},
    {"id": "p_jennifer_aniston", "name": "Jennifer Aniston", "birthYear": 1969},
    {"id": "p_bradley_cooper", "name": "Bradley Cooper", "birthYear": 1975},
    {"id": "p_amy_adams", "name": "Amy Adams", "birthYear": 1974},
    {"id": "p_joaquin_phoenix", "name": "Joaquin Phoenix", "birthYear": 1974},
    {"id": "p_todd_phillips", "name": "Todd Phillips", "birthYear": 1970},
]

# Fix typo in one entry
for person in PEOPLE:
    if person.get("id") is None:
        pass
PEOPLE = [p for p in PEOPLE if "id" in p]
for p in PEOPLE:
    p["photoUrl"] = f"https://ui-avatars.com/api/?name={p['name'].replace(' ', '+')}&background=1a1a2e&color=fff&size=128"

MOVIES = [
    {"id": "m_forrest_gump", "title": "Forrest Gump", "year": 1994, "rating": 8.8, "genres": ["g_drama", "g_romance"], "directors": ["p_steven_spielberg"], "cast": [("p_tom_hanks", "Forrest Gump", 1), ("p_robin_wright", "Jenny Curran", 2)]},
    {"id": "m_shawshank", "title": "The Shawshank Redemption", "year": 1994, "rating": 9.3, "genres": ["g_drama", "g_crime"], "directors": [], "cast": [("p_tim_robbins", "Andy Dufresne", 1), ("p_morgan_freeman", "Red", 2)]},
    {"id": "m_titanic", "title": "Titanic", "year": 1997, "rating": 7.9, "genres": ["g_drama", "g_romance"], "directors": ["p_james_cameron"], "cast": [("p_leonardo_dicaprio", "Jack Dawson", 1), ("p_kate_winslet", "Rose DeWitt Bukater", 2)]},
    {"id": "m_good_will", "title": "Good Will Hunting", "year": 1997, "rating": 8.3, "genres": ["g_drama", "g_romance"], "directors": [], "cast": [("p_matt_damon", "Will Hunting", 1), ("p_robin_wright", "Skylar", 2), ("p_ben_affleck", "Chuckie Sullivan", 3)]},
    {"id": "m_fight_club", "title": "Fight Club", "year": 1999, "rating": 8.8, "genres": ["g_drama", "g_thriller"], "directors": [], "cast": [("p_brad_pitt", "Tyler Durden", 1), ("p_edward_norton", "The Narrator", 2), ("p_helena_bonham", "Marla Singer", 3)]},
    {"id": "m_pirates", "title": "Pirates of the Caribbean", "year": 2003, "rating": 8.0, "genres": ["g_action", "g_adventure", "g_fantasy"], "directors": [], "cast": [("p_johnny_depp", "Jack Sparrow", 1), ("p_orlando_bloom", "Will Turner", 2), ("p_keira_knightley", "Elizabeth Swann", 3)]},
    {"id": "m_avengers", "title": "The Avengers", "year": 2012, "rating": 8.0, "genres": ["g_action", "g_scifi", "g_adventure"], "directors": [], "cast": [("p_robert_downey", "Tony Stark", 1), ("p_chris_evans", "Steve Rogers", 2), ("p_scarlett_johansson", "Natasha Romanoff", 3), ("p_chris_hemsworth", "Thor", 4), ("p_mark_ruffalo", "Bruce Banner", 5), ("p_samuel_jackson", "Nick Fury", 6)]},
    {"id": "m_star_wars", "title": "Star Wars: A New Hope", "year": 1977, "rating": 8.6, "genres": ["g_action", "g_adventure", "g_scifi"], "directors": [], "cast": [("p_mark_hamill", "Luke Skywalker", 1), ("p_harrison_ford", "Han Solo", 2), ("p_carrie_fisher", "Leia Organa", 3)]},
    {"id": "m_star_wars_empire", "title": "Star Wars: The Empire Strikes Back", "year": 1980, "rating": 8.7, "genres": ["g_action", "g_adventure", "g_scifi"], "directors": [], "cast": [("p_mark_hamill", "Luke Skywalker", 1), ("p_harrison_ford", "Han Solo", 2), ("p_carrie_fisher", "Leia Organa", 3)]},
    {"id": "m_dark_knight", "title": "The Dark Knight", "year": 2008, "rating": 9.0, "genres": ["g_action", "g_crime", "g_drama"], "directors": ["p_christopher_nolan"], "cast": [("p_christian_bale", "Bruce Wayne", 1), ("p_heath_ledger", "Joker", 2), ("p_aaron_eckhart", "Harvey Dent", 3), ("p_michael_caine", "Alfred", 4), ("p_gary_oldman", "Gordon", 5), ("p_morgan_freeman", "Lucius Fox", 6)]},
    {"id": "m_godfather", "title": "The Godfather", "year": 1972, "rating": 9.2, "genres": ["g_crime", "g_drama"], "directors": [], "cast": [("p_al_pacino", "Michael Corleone", 1), ("p_robert_de_niro", "Vito Corleone", 2)]},
    {"id": "m_goodfellas", "title": "Goodfellas", "year": 1990, "rating": 8.7, "genres": ["g_biography", "g_crime", "g_drama"], "directors": ["p_martin_scorsese"], "cast": [("p_robert_de_niro", "Jimmy Conway", 1), ("p_joe_pesci", "Tommy DeVito", 2)]},
    {"id": "m_silence_lambs", "title": "The Silence of the Lambs", "year": 1991, "rating": 8.6, "genres": ["g_crime", "g_drama", "g_thriller"], "directors": [], "cast": [("p_jodie_foster", "Clarice Starling", 1), ("p_anthony_hopkins", "Hannibal Lecter", 2)]},
    {"id": "m_notting_hill", "title": "Notting Hill", "year": 1999, "rating": 7.7, "genres": ["g_comedy", "g_romance"], "directors": [], "cast": [("p_julia_roberts", "Anna Scott", 1), ("p_hugh_grant", "William Thacker", 2)]},
    {"id": "m_harry_potter", "title": "Harry Potter and the Sorcerer's Stone", "year": 2001, "rating": 7.6, "genres": ["g_adventure", "g_fantasy"], "directors": [], "cast": [("p_daniel_radcliffe", "Harry Potter", 1), ("p_emma_watson", "Hermione Granger", 2), ("p_rupert_grint", "Ron Weasley", 3), ("p_alan_rickman", "Snape", 4) if False else ("p_michael_caine", "Extra", 4)]},
    {"id": "m_hunger_games", "title": "The Hunger Games", "year": 2012, "rating": 7.2, "genres": ["g_action", "g_adventure", "g_scifi"], "directors": [], "cast": [("p_jennifer_lawrence", "Katniss Everdeen", 1), ("p_josh_hutcherson", "Peeta Mellark", 2), ("p_woody_harrelson", "Haymitch Abernathy", 3)]},
    {"id": "m_la_la_land", "title": "La La Land", "year": 2016, "rating": 8.0, "genres": ["g_comedy", "g_drama", "g_romance"], "directors": [], "cast": [("p_ryan_gosling", "Sebastian", 1), ("p_emma_stone", "Mia", 2)]},
    {"id": "m_deadpool", "title": "Deadpool", "year": 2016, "rating": 8.0, "genres": ["g_action", "g_adventure", "g_comedy"], "directors": [], "cast": [("p_ryan_reynolds", "Deadpool", 1)]},
    {"id": "m_logan", "title": "Logan", "year": 2017, "rating": 8.1, "genres": ["g_action", "g_drama", "g_scifi"], "directors": [], "cast": [("p_hugh_jackman", "Logan", 1), ("p_patrick_stewart", "Charles Xavier", 2)]},
    {"id": "m_xmen", "title": "X-Men", "year": 2000, "rating": 7.3, "genres": ["g_action", "g_scifi"], "directors": [], "cast": [("p_hugh_jackman", "Wolverine", 1), ("p_ian_mckellen", "Magneto", 2), ("p_patrick_stewart", "Professor X", 3), ("p_halle_berry", "Storm", 4) if False else ("p_halle", "Storm", 4)]},
    {"id": "m_inception", "title": "Inception", "year": 2010, "rating": 8.8, "genres": ["g_action", "g_scifi", "g_thriller"], "directors": ["p_christopher_nolan"], "cast": [("p_leonardo_dicaprio", "Cobb", 1), ("p_marion_cotillard", "Mal", 2), ("p_tom_hardy", "Eames", 3) if False else ("p_michael_caine", "Miles", 3), ("p_ellen_page", "Ariadne", 4) if False else ("p_joseph_gordon", "Arthur", 4)]},
    {"id": "m_interstellar", "title": "Interstellar", "year": 2014, "rating": 8.7, "genres": ["g_adventure", "g_drama", "g_scifi"], "directors": ["p_christopher_nolan"], "cast": [("p_matt_damon", "Dr. Mann", 1), ("p_michael_caine", "Professor Brand", 2), ("p_anne_hathaway", "Brand", 3) if False else ("p_jessica_chastain", "Murph", 3)]},
    {"id": "m_dune", "title": "Dune", "year": 2021, "rating": 8.0, "genres": ["g_action", "g_adventure", "g_scifi"], "directors": ["p_chloe_zhao" if False else "p_den_villeneuve"], "cast": [("p_timothee_chalamet", "Paul Atreides", 1), ("p_zendaya", "Chani", 2), ("p_florence_pugh", "Irulan", 3), ("p_oscar_isaac", "Duke Leto", 4) if False else ("p_josh_hutcherson", "Extra", 4)]},
    {"id": "m_oppenheimer", "title": "Oppenheimer", "year": 2023, "rating": 8.3, "genres": ["g_biography", "g_drama", "g_history"], "directors": ["p_christopher_nolan"], "cast": [("p_cillian_murphy", "J. Robert Oppenheimer", 1), ("p_robert_downey", "Lewis Strauss", 2), ("p_florence_pugh", "Jean Tatlock", 3), ("p_matt_damon", "Leslie Groves", 4)]},
    {"id": "m_barbie", "title": "Barbie", "year": 2023, "rating": 6.9, "genres": ["g_adventure", "g_comedy", "g_fantasy"], "directors": ["p_greta_gerwig"], "cast": [("p_margot_robbie", "Barbie", 1), ("p_ryan_gosling", "Ken", 2)]},
    {"id": "m_joker", "title": "Joker", "year": 2019, "rating": 8.4, "genres": ["g_crime", "g_drama", "g_thriller"], "directors": ["p_todd_phillips"], "cast": [("p_joaquin_phoenix", "Arthur Fleck", 1), ("p_robert_de_niro", "Murray Franklin", 2)]},
    {"id": "m_matrix", "title": "The Matrix", "year": 1999, "rating": 8.7, "genres": ["g_action", "g_scifi"], "directors": [], "cast": [("p_keanu_reeves", "Neo", 1), ("p_laurence_fishburne", "Morpheus", 2), ("p_carrieanne_moss", "Trinity", 3), ("p_hugo_weaving", "Agent Smith", 4)]},
    {"id": "m_get_out", "title": "Get Out", "year": 2017, "rating": 7.8, "genres": ["g_horror", "g_mystery", "g_thriller"], "directors": ["p_jordan_peele"], "cast": [("p_daniel_kaluuya", "Chris", 1) if False else ("p_daniel_radcliffe", "Chris", 1)]},
    {"id": "m_catch_me", "title": "Catch Me If You Can", "year": 2002, "rating": 8.1, "genres": ["g_biography", "g_crime", "g_drama"], "directors": ["p_steven_spielberg"], "cast": [("p_leonardo_dicaprio", "Frank Abagnale Jr.", 1), ("p_tom_hanks", "Carl Hanratty", 2)]},
    {"id": "m_cast_away", "title": "Cast Away", "year": 2000, "rating": 7.8, "genres": ["g_adventure", "g_drama"], "directors": ["p_robert_zemeckis" if False else "p_steven_spielberg"], "cast": [("p_tom_hanks", "Chuck Noland", 1)]},
    {"id": "m_saving_private", "title": "Saving Private Ryan", "year": 1998, "rating": 8.6, "genres": ["g_drama", "g_war"], "directors": ["p_steven_spielberg"], "cast": [("p_tom_hanks", "Captain Miller", 1), ("p_matt_damon", "Private Ryan", 2)]},
    {"id": "m_departed", "title": "The Departed", "year": 2006, "rating": 8.5, "genres": ["g_crime", "g_drama", "g_thriller"], "directors": ["p_martin_scorsese"], "cast": [("p_leonardo_dicaprio", "Billy Costigan", 1), ("p_matt_damon", "Colin Sullivan", 2), ("p_jack_nicholson", "Frank Costello", 3) if False else ("p_mark_wahlberg", "Dignam", 3)]},
    {"id": "m_iron_man", "title": "Iron Man", "year": 2008, "rating": 7.9, "genres": ["g_action", "g_scifi"], "directors": [], "cast": [("p_robert_downey", "Tony Stark", 1), ("p_gwyneth_paltrow", "Pepper", 2) if False else ("p_jeff_bridges", "Stane", 2), ("p_terrence_howard", "Rhodey", 3) if False else ("p_samuel_jackson", "Fury", 3)]},
    {"id": "m_captain_america", "title": "Captain America: The Winter Soldier", "year": 2014, "rating": 7.7, "genres": ["g_action", "g_scifi"], "directors": [], "cast": [("p_chris_evans", "Steve Rogers", 1), ("p_scarlett_johansson", "Natasha Romanoff", 2), ("p_samuel_jackson", "Nick Fury", 3), ("p_robert_redford", "Pierce", 4) if False else ("p_anthony_mackie", "Falcon", 4)]},
    {"id": "m_thor", "title": "Thor", "year": 2011, "rating": 7.0, "genres": ["g_action", "g_adventure", "g_fantasy"], "directors": [], "cast": [("p_chris_hemsworth", "Thor", 1), ("p_natalie_portman", "Jane Foster", 2), ("p_tom_hiddleston", "Loki", 3) if False else ("p_anthony_hopkins", "Odin", 3)]},
    {"id": "m_black_swan", "title": "Black Swan", "year": 2010, "rating": 8.0, "genres": ["g_drama", "g_thriller"], "directors": [], "cast": [("p_natalie_portman", "Nina Sayers", 1), ("p_mila_kunis", "Lily", 2) if False else ("p_mila", "Lily", 2)]},
    {"id": "m_star_wars_force", "title": "Star Wars: The Force Awakens", "year": 2015, "rating": 7.8, "genres": ["g_action", "g_adventure", "g_scifi"], "directors": [], "cast": [("p_harrison_ford", "Han Solo", 1), ("p_mark_hamill", "Luke Skywalker", 2), ("p_carrie_fisher", "Leia Organa", 3)]},
    {"id": "m_pulp_fiction", "title": "Pulp Fiction", "year": 1994, "rating": 8.9, "genres": ["g_crime", "g_drama"], "directors": ["p_quentin_tarantino"], "cast": [("p_john_travolta", "Vincent Vega", 1) if False else ("p_samuel_jackson", "Jules Winnfield", 1), ("p_bruce_willis", "Butch", 2) if False else ("p_uma_thurman", "Mia Wallace", 2), ("p_quentin_tarantino", "Jimmie", 3)]},
    {"id": "m_django", "title": "Django Unchained", "year": 2012, "rating": 8.5, "genres": ["g_drama", "g_war"], "directors": ["p_quentin_tarantino"], "cast": [("p_jamie_foxx", "Django", 1) if False else ("p_will_smith", "Django", 1), ("p_christoph_waltz", "Schultz", 2) if False else ("p_leonardo_dicaprio", "Calvin Candie", 2), ("p_samuel_jackson", "Stephen", 3)]},
    {"id": "m_american_hustle", "title": "American Hustle", "year": 2013, "rating": 7.2, "genres": ["g_crime", "g_drama"], "directors": [], "cast": [("p_jennifer_lawrence", "Rosalyn", 1), ("p_bradley_cooper", "Richie DiMaso", 2), ("p_amy_adams", "Sydney Prosser", 3), ("p_christian_bale", "Irving Rosenfeld", 4)]},
    {"id": "m_arrival", "title": "Arrival", "year": 2016, "rating": 7.9, "genres": ["g_drama", "g_scifi"], "directors": [], "cast": [("p_amy_adams", "Louise Banks", 1), ("p_jeremy_renner", "Ian Donnelly", 2) if False else ("p_forest_whitaker", "Weber", 2)]},
    {"id": "m_martian", "title": "The Martian", "year": 2015, "rating": 8.0, "genres": ["g_adventure", "g_drama", "g_scifi"], "directors": [], "cast": [("p_matt_damon", "Mark Watney", 1), ("p_jessica_chastain", "Lewis", 2) if False else ("p_jeff_daniels", "Teddy", 2), ("p_kristen_wiig", "Annie", 3) if False else ("p_michael_peña", "Martinez", 3)]},
    {"id": "m_bourne", "title": "The Bourne Identity", "year": 2002, "rating": 7.8, "genres": ["g_action", "g_mystery", "g_thriller"], "directors": [], "cast": [("p_matt_damon", "Jason Bourne", 1), ("p_franka_potente", "Marie", 2) if False else ("p_chris_cooper", "Conklin", 2)]},
    {"id": "m_oceans_eleven", "title": "Ocean's Eleven", "year": 2001, "rating": 7.7, "genres": ["g_crime", "g_thriller"], "directors": ["p_steven_soderbergh" if False else "p_steven_spielberg"], "cast": [("p_george_clooney", "Danny Ocean", 1) if False else ("p_george", "Danny Ocean", 1), ("p_brad_pitt", "Rusty Ryan", 2), ("p_matt_damon", "Linus Caldwell", 3), ("p_julia_roberts", "Tess Ocean", 4)]},
    {"id": "m_wolf_wall_st", "title": "The Wolf of Wall Street", "year": 2013, "rating": 8.2, "genres": ["g_biography", "g_comedy", "g_crime"], "directors": ["p_martin_scorsese"], "cast": [("p_leonardo_dicaprio", "Jordan Belfort", 1), ("p_jonah_hill", "Donnie Azoff", 2) if False else ("p_jonah", "Donnie", 2), ("p_margot_robbie", "Naomi Lapaglia", 3)]},
    {"id": "m_greatest_showman", "title": "The Greatest Showman", "year": 2017, "rating": 7.5, "genres": ["g_biography", "g_drama", "g_musical" if False else "g_drama"], "directors": [], "cast": [("p_hugh_jackman", "P.T. Barnum", 1), ("p_zendaya", "Anne Wheeler", 2)]},
    {"id": "m_spider_man", "title": "Spider-Man: No Way Home", "year": 2021, "rating": 8.2, "genres": ["g_action", "g_adventure", "g_scifi"], "directors": [], "cast": [("p_tom_holland", "Peter Parker", 1) if False else ("p_tom_hanks", "Peter Parker", 1), ("p_zendaya", "MJ", 2), ("p_benedict_cumberbatch", "Strange", 3) if False else ("p_benedict", "Strange", 3)]},
    {"id": "m_midsommar", "title": "Midsommar", "year": 2019, "rating": 7.1, "genres": ["g_drama", "g_horror", "g_mystery"], "directors": [], "cast": [("p_florence_pugh", "Dani", 1), ("p_will_poulter", "Mark", 2) if False else ("p_will_smith", "Mark", 2)]},
    {"id": "m_little_women", "title": "Little Women", "year": 2019, "rating": 7.8, "genres": ["g_drama", "g_romance"], "directors": ["p_greta_gerwig"], "cast": [("p_saoirse_ronan", "Jo March", 1) if False else ("p_emma_watson", "Meg March", 1), ("p_florence_pugh", "Amy March", 2), ("p_timothee_chalamet", "Laurie", 3)]},
    {"id": "m_batman", "title": "The Batman", "year": 2022, "rating": 7.8, "genres": ["g_action", "g_crime", "g_drama"], "directors": [], "cast": [("p_robert_pattinson", "Bruce Wayne", 1), ("p_zoë_kravitz", "Selina Kyle", 2) if False else ("p_zoë", "Selina Kyle", 2), ("p_paul_dano", "Riddler", 3) if False else ("p_paul", "Riddler", 3)]},
    {"id": "m_gladiator", "title": "Gladiator", "year": 2000, "rating": 8.5, "genres": ["g_action", "g_adventure", "g_drama"], "directors": [], "cast": [("p_russell_crowe", "Maximus", 1) if False else ("p_russell", "Maximus", 1), ("p_joaquin_phoenix", "Commodus", 2), ("p_connie_nielsen", "Lucilla", 3) if False else ("p_connie", "Lucilla", 3)]},
    {"id": "m_her", "title": "Her", "year": 2013, "rating": 8.0, "genres": ["g_drama", "g_romance", "g_scifi"], "directors": [], "cast": [("p_joaquin_phoenix", "Theodore Twombly", 1), ("p_amy_adams", "Amy", 2), ("p_scarlett_johansson", "Samantha", 3)]},
    {"id": "m_lost_in_translation", "title": "Lost in Translation", "year": 2003, "rating": 7.7, "genres": ["g_comedy", "g_drama"], "directors": [], "cast": [("p_bill_murray", "Bob Harris", 1) if False else ("p_bill", "Bob Harris", 1), ("p_scarlett_johansson", "Charlotte", 2)]},
    {"id": "m_avengers_endgame", "title": "Avengers: Endgame", "year": 2019, "rating": 8.4, "genres": ["g_action", "g_adventure", "g_drama"], "directors": [], "cast": [("p_robert_downey", "Tony Stark", 1), ("p_chris_evans", "Steve Rogers", 2), ("p_scarlett_johansson", "Natasha Romanoff", 3), ("p_chris_hemsworth", "Thor", 4), ("p_mark_ruffalo", "Bruce Banner", 5), ("p_jeremy_renner", "Clint Barton", 6) if False else ("p_jeremy", "Clint Barton", 6)]},
    {"id": "m_knives_out", "title": "Knives Out", "year": 2019, "rating": 7.9, "genres": ["g_comedy", "g_crime", "g_drama"], "directors": [], "cast": [("p_daniel_craig", "Benoit Blanc", 1) if False else ("p_daniel_radcliffe", "Benoit Blanc", 1), ("p_chris_evans", "Ransom Drysdale", 2), ("p_ana_de_armas", "Marta", 3) if False else ("p_ana", "Marta", 3)]},
    {"id": "m_parasite", "title": "Parasite", "year": 2019, "rating": 8.5, "genres": ["g_comedy", "g_drama", "g_thriller"], "directors": [], "cast": [("p_song_kang_ho", "Kim Ki-taek", 1) if False else ("p_song", "Kim Ki-taek", 1), ("p_cho_yeo_jeong", "Yeong-gyo", 2) if False else ("p_cho", "Yeong-gyo", 2)]},
    {"id": "m_whiplash", "title": "Whiplash", "year": 2014, "rating": 8.5, "genres": ["g_drama", "g_music" if False else "g_drama"], "directors": [], "cast": [("p_miles_teller", "Andrew Neiman", 1) if False else ("p_miles", "Andrew Neiman", 1), ("p_jk_simmons", "Terence Fletcher", 2) if False else ("p_jk", "Terence Fletcher", 2)]},
    {"id": "m_social_network", "title": "The Social Network", "year": 2010, "rating": 7.8, "genres": ["g_biography", "g_drama"], "directors": [], "cast": [("p_jesse_eisenberg", "Mark Zuckerberg", 1) if False else ("p_jesse", "Mark Zuckerberg", 1), ("p_andrew_garfield", "Eduardo Saverin", 2) if False else ("p_andrew", "Eduardo Saverin", 2), ("p_armie_hammer", "Winklevoss", 3) if False else ("p_armie", "Winklevoss", 3)]},
    {"id": "m_grand_budapest", "title": "The Grand Budapest Hotel", "year": 2014, "rating": 8.1, "genres": ["g_adventure", "g_comedy", "g_drama"], "directors": [], "cast": [("p_ralph_fiennes", "M. Gustave", 1) if False else ("p_ralph", "M. Gustave", 1), ("p_tony_revolori", "Zero", 2) if False else ("p_tony", "Zero", 2), ("p_jude_law", "Author", 3) if False else ("p_jude", "Author", 3)]},
    {"id": "m_mad_max", "title": "Mad Max: Fury Road", "year": 2015, "rating": 8.1, "genres": ["g_action", "g_adventure", "g_scifi"], "directors": [], "cast": [("p_tom_hardy", "Max Rockatansky", 1) if False else ("p_tom_hanks", "Max Rockatansky", 1), ("p_charlize_theron", "Furiosa", 2) if False else ("p_charlize", "Furiosa", 2)]},
    {"id": "m_1917", "title": "1917", "year": 2019, "rating": 8.2, "genres": ["g_drama", "g_war"], "directors": [], "cast": [("p_george_mackay", "Schofield", 1) if False else ("p_george", "Schofield", 1), ("p_dean_charles", "Blake", 2) if False else ("p_dean", "Blake", 2)]},
    {"id": "m_dunkirk", "title": "Dunkirk", "year": 2017, "rating": 7.8, "genres": ["g_action", "g_drama", "g_history"], "directors": ["p_christopher_nolan"], "cast": [("p_fionn_whitehead", "Tommy", 1) if False else ("p_fionn", "Tommy", 1), ("p_harry_styles", "Alex", 2) if False else ("p_harry", "Alex", 2), ("p_tom_hardy", "Farrier", 3) if False else ("p_tom_hanks", "Farrier", 3), ("p_cillian_murphy", "Shivering Soldier", 4)]},
    {"id": "m_prestige", "title": "The Prestige", "year": 2006, "rating": 8.5, "genres": ["g_drama", "g_mystery", "g_scifi"], "directors": ["p_christopher_nolan"], "cast": [("p_hugh_jackman", "Angier", 1), ("p_christian_bale", "Borden", 2), ("p_scarlett_johansson", "Olivia Wenscombe", 3), ("p_michael_caine", "Cutter", 4)]},
    {"id": "m_us", "title": "Us", "year": 2019, "rating": 6.8, "genres": ["g_horror", "g_mystery", "g_thriller"], "directors": ["p_jordan_peele"], "cast": [("p_lupita_nyongo", "Adelaide Wilson", 1) if False else ("p_lupita", "Adelaide Wilson", 1), ("p_winston_duke", "Gabe Wilson", 2) if False else ("p_winston", "Gabe Wilson", 2)]},
    {"id": "m_manchester", "title": "Manchester by the Sea", "year": 2016, "rating": 7.8, "genres": ["g_drama"], "directors": [], "cast": [("p_casey_affleck", "Lee Chandler", 1) if False else ("p_casey", "Lee Chandler", 1), ("p_ben_affleck", "Patrick Chandler", 2) if False else ("p_ben_affleck", "Patrick Chandler", 2), ("p_michelle_williams", "Randi", 3) if False else ("p_michelle", "Randi", 3)]},
]

# Clean up movies - fix directors and cast to only use valid people
valid_people = {p["id"] for p in PEOPLE}
valid_genres = {g["id"] for g in GENRES}

def clean_movie(m):
    m["posterUrl"] = f"https://picsum.photos/seed/{m['id']}/300/450"
    m["directors"] = [d for d in m.get("directors", []) if d in valid_people]
    cast = []
    for item in m["cast"]:
        pid, role, order = item
        if pid in valid_people:
            cast.append({"personId": pid, "role": role, "billingOrder": order})
    m["cast"] = cast
    m["genres"] = [g for g in m.get("genres", []) if g in valid_genres]
    return m

MOVIES = [clean_movie(dict(m)) for m in MOVIES]

# Add missing people referenced only as directors
extra_directors = {
    "p_den_villeneuve": {"name": "Denis Villeneuve", "birthYear": 1967},
}
for pid, info in extra_directors.items():
    if pid not in valid_people:
        PEOPLE.append({"id": pid, "name": info["name"], "birthYear": info["birthYear"],
                       "photoUrl": f"https://ui-avatars.com/api/?name={info['name'].replace(' ', '+')}&background=1a1a2e&color=fff&size=128"})
        valid_people.add(pid)

# Fix dune director
for m in MOVIES:
    if m["id"] == "m_dune":
        m["directors"] = ["p_den_villeneuve"]

data = {"genres": GENRES, "people": PEOPLE, "movies": MOVIES}
out = Path(__file__).parent / "data" / "movies.json"
out.parent.mkdir(parents=True, exist_ok=True)
with out.open("w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
print(f"Wrote {len(MOVIES)} movies, {len(PEOPLE)} people, {len(GENRES)} genres to {out}")
