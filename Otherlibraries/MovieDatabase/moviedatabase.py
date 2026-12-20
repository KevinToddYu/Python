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

#explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
#fig, ax = plt.subplots()
#ax.pie(no_of_movies, explode=explode, shadow=True, labels=directors, autopct=lambda p: f'{p * sum(no_of_movies) / 100:.0f}', rotatelabels=True, radius=1)
#plt.show()

directors = ["Steven Spielberg", "Clint Eastwood", "Woody Allen", "Martin Scorsese"]
colors = ['b', 'g', 'r', 'k']
years = []
ratings = []
for i in directors:
    tempyears = cur.execute('''SELECT title_year
    FROM movies
    WHERE director_name = ?
    ORDER BY title_year;
    ''', (i,)).fetchall()

    tempratings = cur.execute('''SELECT imdb_score
    FROM movies
    WHERE director_name = ?
    ORDER BY title_year;
    ''', (i,)).fetchall()

    years.append(tempyears)
    ratings.append(tempratings)

print(years, ratings)
con.close()

fig = plt.figure()
fig.set_size_inches(8, 6)
for i in range(len(directors)):
    plt.plot(years[i], ratings[i], colors[i])
plt.show()