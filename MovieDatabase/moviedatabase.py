#import sqlite library for data management and matplotlib for graphing
import sqlite3
import numpy as np
import matplotlib.pyplot as plt


#init
con = sqlite3.connect(r'C:\Users\kevin\OneDrive\Desktop\Personal\Productivity\Projects\Python\MovieDatabase\imdb.db')
con.row_factory = lambda cursor, row: row[0]
cur = con.cursor()

directors = cur.execute('''SELECT director_name as Director
                            FROM movies
                            where director_name is not ''
                            GROUP BY director_name
                            ORDER BY count(movie_title) DESC
                            LIMIT 10;''').fetchall()
print(directors)

no_of_movies = cur.execute('''
                            SELECT count(movie_title) as Number_of_movies
                            FROM movies
                            where director_name is not ''
                            GROUP BY director_name
                            ORDER BY Number_of_movies DESC
                            LIMIT 10;''').fetchall()
print(no_of_movies)

con.close()


fig, ax = plt.subplots()
ax.pie(no_of_movies, labels=directors, autopct=lambda p: f'{p * sum(no_of_movies) / 100:.0f}')
plt.show()