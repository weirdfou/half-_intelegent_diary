from textblob import TextBlob
import datetime
import sqlite3

class Diary_Entry:
    def __init__(self,text,date):
        self.text = text
        self.date = datetime.datetime.strptime(date, "%Y-%m-%d")

    def show_time(self):
        return str(self.date)[:10]
    
    def calculate_polarity(self):
        ready_for_pol =TextBlob(self.text)
        score = ready_for_pol.sentiment.polarity
        if score > 0: return f"it was a good day for you. your day score:{score}"
        if score < 0: return f"it was a bad day for you. your day score:{score}"
        if score == 0: return "it was a normal day for you"
    
class Diary_Databas:
    def __init__(self):
        self.con = sqlite3.connect("diary.db")
        self.c = self.con.cursor()
        self.c.execute("""CREATE TABLE IF NOT EXISTS diary_entries(
            diary_text TEXT,     
            weekly_polarity TEXT,
            date DATETIME TEXT                                                
        )
        """)
    def save_entries(self, entry: Diary_Entry):
        self.text = entry.text
        self.date =entry.show_time()
        self.polarity = entry.calculate_polarity()
        self.c.execute("""INSERT INTO diary_entries (date, diary_text , weekly_polarity )
                       VALUES (?,?,?)""",
                       (self.date,self.text,self.polarity))
        self.con.commit()
        
    def get_all_entries(self):
        self.c.execute("""SELECT * FROM diary_entries""")
        rows =self.c.fetchall()
        return rows

    def close(self):
        self.con.close()
db = Diary_Databas()
while True:
    menu_diary=  int(input("dou you want to write your story or  see the last ones:" \
    "\n1. write 2.see 3.close"))
    if menu_diary == 1:
        date = input("day")
        text = input("you can insert your memory here")
       

        entry = Diary_Entry(text,date)
        db.save_entries(entry)
    elif menu_diary==2:
       rows= db.get_all_entries()
       for row in rows:
            text, polarity ,date = row
            print(f"date{date}\n{text}\n{polarity}")
    elif menu_diary==3: break

