import sqlite3

conn = sqlite3.connect("parcels.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS parcels (
    track_code TEXT PRIMARY KEY,
    personal_code TEXT,
    status TEXT,
    status_date TEXT
)
""")

conn.commit()


def save_parcel(track, code, status, date):

    cursor.execute("""
    INSERT INTO parcels(track_code, personal_code, status, status_date)
    VALUES(?,?,?,?)
    ON CONFLICT(track_code) DO UPDATE SET
    status=excluded.status,
    status_date=excluded.status_date
    """,(track,code,status,date))

    conn.commit()


def get_by_track(track):

    cursor.execute("""
    SELECT * FROM parcels WHERE track_code=?
    """,(track,))

    return cursor.fetchone()


def get_by_code(code):

    cursor.execute("""
    SELECT * FROM parcels WHERE personal_code=?
    """,(code,))

    return cursor.fetchall()