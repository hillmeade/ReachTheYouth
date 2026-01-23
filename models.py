from datetime import datetime
"""
    # Name: Event Class
    # Desc: Blueprint for event objects that defines structure and properties of youth events
    # Precondition: None
    # Postcondition: Creates an Event object with specified attributes
"""
class Event:
    def __init__(self, id, name, date, location, age_group, category, description):
        self.id = id
        self.name = name
        # Stored as a string e.g.(2010-10-15)
        self.date = date
        self.location = location
        # e.g., "5-12", "13-17"
        self.age_group = age_group
        # e.g., "STEM", "Sports", "Arts"
        self.category = category
        self.description = description
    
    """
        # Name: to_dict - Convert Event to Dictionary
        # Desc: Transforms Event object into a dictionary format for JSON serialization
        # Precondition: Event object must be initialized with all attributes
        # Postcondition: Returns dictionary with all event properties as key-value pairs
    """
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'date': self.date,
            'location': self.location,
            'age_group': self.age_group,
            'category': self.category,
            'description': self.description
        }