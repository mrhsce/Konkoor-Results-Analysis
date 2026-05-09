#By MrHs

"""
This script extracts the konkoor results from files
"""

import os
import sqlite3
from bs4 import BeautifulSoup

#----------------------------------------
# create SQL table and fill it with data
#----------------------------------------
conn = sqlite3.connect('dataset.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS studentResult (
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

)''')

path = "D:\workspace\python\Konkoor results saqqez\export\saghez\html"
for file in os.listdir(path):
    kId = file.split(".")[0]

    file = open(path + os.sep + file, "rb")
    soup = BeautifulSoup(file)

    name = str.strip(soup.select("table tr tr td")[2].text)
    family = str.strip(soup.select("table tr tr td")[3].text)
    folderId = str.strip(soup.select("table tr tr td")[1].text)
    volCode = str.strip(soup.select("table tr tr td")[0].text)
    birthYear = int(str.strip(soup.select("table tr tr td")[4].text))
    nationalId = str.strip(soup.select("table tr tr td")[5].text)
    courseId = str.strip(soup.select("table tr tr td")[7].text)
    if courseId == "---":
        result = 0
        course = ""
        university = ""
        courseId = ""
    else:
        result = 1
        course = str.strip(soup.select("table tr tr td")[6].text).split("|")[0]
        university = str.strip(soup.select("table tr tr td")[6].text).split("|")[1]

    gender = 0
    rowValue = [kId, name, family, gender, birthYear, result, course, courseId, university, nationalId, folderId, volCode]
    c.execute('INSERT INTO studentResult VALUES (?,?,?,?,?,?,?,?,?,?,?,?)', rowValue);
    print(name + " " + family)

conn.commit()
