import sqlite3
from models import Event

DATABASE_NAME = 'events.db'

"""
    # Name: init_db - Initialize Database
    # Desc: Creates the events table in SQLite database if it doesn't already exist
    # Precondition: SQLite3 is available, write permissions in current directory
    # Postcondition: events.db file created with events table containing all necessary columns
"""
def init_db():
    # Connect to database file
    conn = sqlite3.connect(DATABASE_NAME)
    # Cursor allows for the execution of SQL commands
    cursor = conn.cursor()

    # SQL command that creates a table with columns for each event property
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date TEXT NOT NULL,
            location TEXT NOT NULL,
            age_group TEXT NOT NULL
            category TEXT NOT NULL,
            description TEXT
        )               
    ''') 

    # Saves changes to the database
    conn.commit() 
    # Closes the connection to the database file
    conn.close()

"""
    # Name: get_filtered_events - Search Events by Filters
    # Desc: Retrieves events matching specified location and/or category filters
    # Precondition: Database initialized with events table
    # Postcondition: Returns list of Event objects matching filter criteria, empty list if no matches
"""
def get_filtered_events(location=None, category=None):
    conn = sqlite3.Connection(DATABASE_NAME)
    cursor = conn.cursor

    # Builds the SQL query dynamically based on which filters are provided
    query = 'SELECT * FROM events WHERE 1=1'
    params = []

    if location:
        # Like allows for partial matching
        query += ' AND location LIKE ?'
        # % is a wildcard for "contains"
        params.append(f'%{location}%')
    
    if category:
        # Exact match for category
        query += ' AND category = ?'
        params.append(category)
    
    query += ' ORDER BY date'

    # Parameters prevent SQL injection
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close

    # Converts rows to Event objects
    events = []
    for row in rows:
        event = Event(
            id = row[0],
            name =row[1],
            date = row[2],
            location = row[3],
            age_group = row[4],
            category = row[5],
            description = row[6]
        )
        events.append(event)

    return events

"""
    # Name: add_event - Add New Event to Database
    # Desc: Inserts a new event record into the events table
    # Precondition: Database initialized, all parameters provided as strings
    # Postcondition: New event added to database, returns the auto-generated event ID
"""
def add_event(name, date, location, age_group, category, description):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    # '?' placeholders prevent SQL injection
    cursor.execute('''
        INSERT INTO events (name, date, location, age_group, category, description)
        VALUES(?, ?, ?, ?, ?, ?)
    ''', (name, date, location, age_group, category, description))

    conn.commit()
    # Gets the ID that was auto-assigned to this particular event
    event_id = cursor.lastrowid
    conn.close

    return event_id