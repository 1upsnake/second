import sqlite3
connection = sqlite3.connect("lost_property.db")
with open("schema.sql") as file:
    connection.executescript(file.read())
    connection.commit()
    connection.close()
    print("Database created")