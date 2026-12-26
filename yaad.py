"""Kis user ko kaunsi line bol chuke hain. File mein rehta hai, isliye bot band karne par bhi yaad.

Sirf bot ki apni lines save hoti hain, user ke message nahi. Sab bhulana ho to yaad.db delete kar do.
"""
import re
import sqlite3


def core(line):
    """Line ki pehchaan: chhote-bade akshar, comma, emoji ka farak nahi."""
    return " ".join(re.findall(r"\w+|\{\w+\}", line.lower())) or line


class Yaad:
    """Bol chuki lines, sabse purani pehle."""

    def __init__(self, user="", db=None):
        self.user, self.db = user, db
        rows = db.execute("SELECT line FROM bola WHERE user=? ORDER BY rowid", (user,)) if db else ()
        self.lines = {row[0]: None for row in rows}

    def __contains__(self, line):
        return core(line) in self.lines

    def add(self, line):
        key = core(line)
        self.lines.pop(key, None)
        self.lines[key] = None
        if self.db:
            with self.db:
                self.db.execute("REPLACE INTO bola (user, line) VALUES (?, ?)", (self.user, key))

    def forget(self, line):
        """Chuni thi par boli nahi: wapas pool mein."""
        key = core(line)
        self.lines.pop(key, None)
        if self.db:
            with self.db:
                self.db.execute("DELETE FROM bola WHERE user=? AND line=?", (self.user, key))

    def oldest(self, pool):
        """Sab bol chuke hon to woh line jo sabse pehle boli thi."""
        age = {key: i for i, key in enumerate(self.lines)}
        return min(pool, key=lambda t: age.get(core(t), -1))


def open_db(path):
    db = sqlite3.connect(path, check_same_thread=False)
    db.execute("CREATE TABLE IF NOT EXISTS bola (user TEXT, line TEXT, PRIMARY KEY (user, line))")
    return db
