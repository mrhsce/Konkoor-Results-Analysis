#By MrHs

"""
This script extracts the konkoor results from files
"""

import sqlite3
import sys

#----------------------------------------
# create SQL table and fill it with data
#----------------------------------------
conn = sqlite3.connect('dataset.db')
c = conn.cursor()
'''CREATE TABLE IF NOT EXISTS studentResult (
   kId TEXT,
   name TEXT,
   family TEXT,
   gender INTEGER,
   birthYear INTEGER,
   result INTEGER,
   course TEXT,
   courseId TEXT,
   university TEXT,
   nationalId TEXT,
   folderId TEXT,
   volCode TEXT

)'''

orig_stdout = sys.stdout
f = open('out.txt', 'w', encoding='utf-8')
sys.stdout = f

# total = (c.execute("SELECT count(*) FROM studentResult").fetchall()[0][0])
# print("The total count is " + str(total))
# #Boy percentage
# boys = (c.execute("SELECT count(*) FROM studentResult WHERE gender = 1").fetchall()[0][0])
# print("The count of boys is " + str(boys))
# print("The percentage of boys: " + str(round(boys/total, 2)))
#
# #Girl Percentage
# girls = (c.execute("SELECT count(*) FROM studentResult WHERE gender = 0").fetchall()[0][0])
# print("The count of girls is " + str(girls))
# print("The percentage of girls: " + str(round(girls/total, 2)))
#
# #Accepted percentage and count
# accepted = (c.execute("SELECT count(*) FROM studentResult WHERE result = 1").fetchall()[0][0])
# notAccepted = (c.execute("SELECT count(*) FROM studentResult WHERE result = 0").fetchall()[0][0])
# print("The count of accepted is " + str(accepted))
# print("The count of not accepted is " + str(notAccepted))
# print("The percentage of accepted: " + str(round(accepted/total, 2)))
# print("The percentage of not accepted: " + str(round(notAccepted/total, 2)))
#
# #Boys accepted and count
# acceptedBoys = (c.execute("SELECT count(*) FROM studentResult WHERE result = 1 and gender = 1").fetchall()[0][0])
# print("The percentage of accepted boys: " + str(round(acceptedBoys/boys, 2)))
#
# #Girls accepted and count
# acceptedGirls = (c.execute("SELECT count(*) FROM studentResult WHERE result = 1 and gender = 0").fetchall()[0][0])
# print("The percentage of accepted girls: " + str(round(acceptedGirls/girls, 2)))

#Acceptance ordered by uni
f = open('universities.txt', 'w', encoding='utf-8')
sys.stdout = f
c.execute("SELECT count(kId) AS KCount,university FROM studentResult WHERE result = 1 GROUP BY university ORDER BY KCount DESC")
for row in c:
    print(str(row[0]) + "\t" + row[1])
f.close()

#Acceptance ordered by course
f = open('courses.txt', 'w', encoding='utf-8')
sys.stdout = f
c.execute("SELECT count(kId) AS KCount,course FROM studentResult WHERE result = 1 GROUP BY course ORDER BY KCount DESC")
for row in c:
    print(str(row[0]) + "\t" + row[1])
f.close()

#Boys acceptance ordered by course
f = open('boysCourses.txt', 'w', encoding='utf-8')
sys.stdout = f
c.execute("SELECT count(kId) AS KCount,course FROM studentResult WHERE result = 1 and gender = 1 GROUP BY course ORDER BY KCount DESC")
for row in c:
    print(str(row[0]) + "\t" + row[1])
f.close()

#Girls acceptance ordered by course
#Boys acceptance ordered by course
f = open('girlsCourses.txt', 'w', encoding='utf-8')
sys.stdout = f
c.execute("SELECT count(kId) AS KCount,course FROM studentResult WHERE result = 1 and gender = 0 GROUP BY course ORDER BY KCount DESC")
for row in c:
    print(str(row[0]) + "\t" + row[1])
f.close()

#total age polygraph
f = open('age.txt', 'w', encoding='utf-8')
sys.stdout = f
c.execute("SELECT count(kId) AS KCount,birthYear FROM studentResult GROUP BY birthYear ORDER BY birthYear DESC")
for row in c:
    print(str(row[0]) + "\t" + str(96 - row[1]))
f.close()

#boys age polygraph
f = open('boysAge.txt', 'w', encoding='utf-8')
sys.stdout = f
c.execute("SELECT count(kId) AS KCount,birthYear FROM studentResult WHERE gender = 1 GROUP BY birthYear ORDER BY birthYear DESC")
for row in c:
    print(str(row[0]) + "\t" + str(96 - row[1]))
f.close()

#girls age polygraph
f = open('girlsAge.txt', 'w', encoding='utf-8')
sys.stdout = f
c.execute("SELECT count(kId) AS KCount,birthYear FROM studentResult WHERE gender = 0 GROUP BY birthYear ORDER BY birthYear DESC")
for row in c:
    print(str(row[0]) + "\t" + str(96 - row[1]))
f.close()


sys.stdout = orig_stdout