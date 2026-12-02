import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("CREATE TABLE developers (id INTEGER, name TEXT)")
cur.executemany("INSERT INTO developers VALUES (?, ?)", [
    (1, "Noam"),
    (2, "Mor"),
    (3, "Tom"),
])

cur.execute("CREATE TABLE bugs (id INTEGER, title TEXT, severity TEXT, developer_id INTEGER)")
cur.executemany("INSERT INTO bugs VALUES (?, ?, ?, ?)", [
    (1, "Double click shows missing name", "high", 1),
    (2, "Login button not working on mobile", "high", 2),
    (3, "Typo on homepage", "low", 1),
    (4, "Wrong total in cart", "high", 3),
    (5, "Logo blurry in dark mode", "low", 2),
    (6, "Search ignores capital letters", "medium", 1),
])


def run(query):
    print(query)
    for row in cur.execute(query):
        print(row)
    print()


run("SELECT title, developer_id FROM bugs")
run("SELECT bugs.title, developers.name FROM bugs JOIN developers ON bugs.developer_id = developers.id")
run("SELECT bugs.title FROM bugs JOIN developers ON bugs.developer_id = developers.id WHERE developers.name = 'Noam' ")
run("SELECT bugs.title, developers.name FROM bugs join developers on bugs.developer_id = developers.id WHERE bugs.severity = 'high'")
run("SELECT developers.name, COUNT(*) FROM bugs JOIN developers ON bugs.developer_id = developers.id GROUP BY developers.name HAVING COUNT (*) > 1")
run("SELECT developers.name, bugs.title FROM bugs JOIN developers ON bugs.developer_id= developers.id ORDER BY developers.name")
