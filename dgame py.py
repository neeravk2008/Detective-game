import mysql.connector as msc

con = msc.connect(
    host="localhost",
    user="root",
    password="admin"
)
cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS dgame")
cur.execute("USE dgame")

cur.execute("""
CREATE TABLE IF NOT EXISTS logbook(
    id INT AUTO_INCREMENT PRIMARY KEY,
    pname VARCHAR(50),
    suspect VARCHAR(20),
    weapon VARCHAR(50),
    location VARCHAR(50),
    result VARCHAR(10)
)
""")
con.commit()

def questionsuspect():
    print("\nWho do you want to question first?")
    print('''1. Butler
2. Chef
3. Gardener''')
    while True:
        try:
            q1 = int(input("---> "))
            if 1 <= q1 <= 3:
                break
            else:
                print("Choose a valid option.")
        except ValueError:
            print("Enter a number.")
    if q1 == 1:
        print("Butler: I saw the Gardener sneaking into the study earlier.")
    elif q1 == 2:
        print("Chef: The Butler was very nervous at dinner.")
    else:
        print("Gardener: I was pruning the roses all evening.")
    return q1

def witnesstestimony():
    print("\nYou meet a maid who witnessed something suspicious.")
    print('''What do you ask her?
1. Did you see anyone near the study?
2. Did you hear any strange noises?
3. Did you see the gardener today?''')
    while True:
        try:
            qx = int(input("--> "))
            if 1 <= qx <= 3:
                break
            else:
                print("Choose a valid option.")
        except ValueError:
            print("Enter a number.")
    
    if qx == 1:
        print("Maid: Yes… the Gardener rushed out looking scared!")
        c = "gardenerseen"
    elif qx == 2:
        print("Maid: I heard a loud thud… like something heavy falling.")
        c = "loudnoise"
    else:
        print("Maid: The Gardener's boots were muddy... but he claimed he never left the rose garden.")
        c = "muddiness"
    return c

def examinescene():
    print("\nWhat do you want to examine?")
    print('''1. Body
2. Murder Weapon
3. Room''')
    while True:
        try:
            q2 = int(input("--> "))
            if 1 <= q2 <= 3:
                break
            else:
                print("Choose a valid option.")
        except ValueError:
            print("Enter a number.")
    if q2 == 1 or q2 == 2:
        print("You found a heavy statue with blood on it." 
              if q2 == 2
              else "The victim was hit on the head.")
        w = "statue"
        l = ""
    else:
        print("The window is open. Footprints lead outside.")
        w = ""
        l = "garden"
    return q2, w, l

def searchplace(l):
    print("\nWhere do you want to search next?")
    print('''1. Kitchen
2. Garden
3. Library''')
    while True:
        try:
            q3 = int(input("--> "))
            if 1 <= q3 <= 3:
                break
            else:
                print("Choose a valid option.")
        except ValueError:
            print("Enter a number.")
    if q3 == 2:
        print("You find muddy footprints matching the gardener’s boots.")
        l = "garden"
    elif q3 == 1:
        print("You find nothing unusual in the kitchen.")
    else:
        print("The library is undisturbed.")
    return q3, l

def checkkiller(s, w, l):
    print("\nTime to name the killer.")
    for i in range(len(s)):
        print(str(i + 1) + ". " + s[i])
    while True:
        try:
            fs = int(input("--> "))
            if 1 <= fs <= len(s):
                break
            else:
                print("Choose a valid option.")
        except ValueError:
            print("Enter a number.")
    cs = s[fs - 1]
    if fs == 3 and w == "statue" and l == "garden":
        print('''\nThe clues match.
The Gardener breaks and confesses.
CASE SOLVED''')
        r = "Win"
    else:
        print('''\nYour accusation was wrong.
The real killer slips away.
LOSER''')
        r = "Lose"
    return fs, cs, r

while True:
    print("\n" + "="*40)
    print("      WELCOME TO THE DETECTIVE GAME ")
    print("="*40)
    print('''A stormy night. A murder in Ravenwood Mansion.
Three suspects. One truth.
Detective — find the killer.''')
    p = input("Enter your name: ")
    s = ["Butler", "Chef", "Gardener"]
    w = ""
    l = ""
    q1 = questionsuspect()
    c = witnesstestimony()
    q2, w, l = examinescene()
    q3, l = searchplace(l)
    fs, cs, r = checkkiller(s, w, l)

    cur.execute("""
        INSERT INTO logbook(pname, suspect, weapon, location, result)
        VALUES (%s, %s, %s, %s, %s)
    """, (p, cs, w, l, r))
    con.commit()

    lg = input("\nDo you want to view save logs? (Y/N): ")
    if lg.lower() == "y":
        print("\nPrevious Game Results:")
        cur.execute("SELECT * FROM logbook")
        for row in cur.fetchall():
            print(row)

    pa = input("\nDo you want to try again? (Y/N): ")
    if pa.lower() == "n":
        print("GAME OVER")
        break
    elif pa.lower() == "y":
        continue
    else:
        print("INVALID INPUT SO EXITING")
        break
