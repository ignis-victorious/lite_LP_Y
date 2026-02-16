#
#  Import LIBRARIES
import sqlite3
from sqlite3 import Connection, Cursor

#  Import FILES
#  ––––––––––––––––––––––
#
#


connection: Connection = sqlite3.connect(database="demo.db")
cursor: Cursor = connection.cursor()

query: str = """
    CREATE TABLE IF NOT EXISTS student (
        id INTEGER PRIMARY KEY, 
        name TEXT, 
        age INTEGER
        )
    """

cursor.execute(query)
cursor.execute("INSERT INTO student VALUES (?, ?, ?)", (1, "John", 25))

data: list[tuple[int, str, int]] = [
    (2, "Joe", 23),
    (3, "Elle", 20),
    (4, "Jim", 25),
]

cursor.executemany("INSERT INTO student VALUES (?, ?, ?)", data)
connection.commit()

cursor.execute("SELECT * FROM student")
rows: list[tuple[int, str, int]] = cursor.fetchall()
for row in rows:
    print(row)


connection.close()


# def main():
#     print("Hello from lite-lp-y!")


# if __name__ == "__main__":
#     main()
