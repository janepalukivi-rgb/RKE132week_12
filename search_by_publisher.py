
import sqlite3

def get_publisher_by_name (publisher_name):

    with sqlite3.connect("DB/TopGamesDB.db") as connection:
        cursor = connection.cursor()

        cursor.execute("""SELECT Game.name, Publisher.name
            FROM Game
            JOIN GamePublisher ON Game.id = GamePublisher.gameId
            JOIN Publisher ON Publisher.id = GamePublisher.publisherId
            WHERE LOWER(Publisher.name) = LOWER(?)
            ORDER BY Game.name;
            """, (publisher_name,))
        
        return cursor.fetchall()
    
games= get_publisher_by_name("CD Projekt Red")
print(games)