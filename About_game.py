
import sqlite3

def get_all_games():

    with sqlite3.connect("DB/TopGamesDB.db") as connection:
        cursor = connection.cursor()

        cursor.execute("""SELECT id, name, releaseYear
            FROM Game
            ORDER BY releaseYear;
        """)

        return cursor.fetchall()



def get_games_with_genres():

     with sqlite3.connect("DB/TopGamesDB.db") as connection:
        cursor = connection.cursor()

        cursor.execute("""SELECT Game.name, Genre.name
           FROM Game
           JOIN GenreInGame ON Game.id = GenreInGame.gameId
           JOIN Genre ON Genre.id = GenreInGame.genreId
           ORDER BY Game.name, Genre.name;
        """)

        return cursor.fetchall()
    

def search_games(keyword):

    with sqlite3.connect("DB/TopGamesDB.db") as connection:
       cursor = connection.cursor()

       keyword_lower = keyword.lower()
       cursor.execute("""
            Select id, name, releaseYear
            From Game
            where lower(name) like ?
            order by name;
        """, (f"%{keyword_lower}%",))
       
    return cursor.fetchall()

games = search_games("witch")

for game in games:
    print(game)


games = get_games_with_genres()


for game in games:
    print(f"Game {game[0]}. genre: {game[1]},")