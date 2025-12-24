# clubs_data.py - Python file containing data for the school clubs.
clubs = {
    "robotics": {
        "name": "Robotics Club",
        "description": "Design, build, and program robots.",
        "meeting_time": "Every Tuesday 3:45-5:30 PM",
        "location": "Computer Lab",
        "advisor": "Ms. Onofre",
        "members": "7",
        "category": "Academic"
    },
    "debate": {
        "name": "Debate Club",
        "description": "Develop public speaking and critical thinking skills through debates.",
        "meeting_time": "Every Wednesday 4:00-5:30 PM",
        "location": "Room 203",
        "advisor": "Sir Penan",
        "members": "12",
        "category": "Academic"
    },
    "art": {
        "name": "Art Club",
        "description": "Explore various art forms including painting, drawing, and sculpture.",
        "meeting_time": "Every Monday 3:30-5:00 PM",
        "location": "Art Room",
        "advisor": "Ms. Llanes",
        "members": "15",
        "category": "Arts"
    },
    "music": {
        "name": "Music Club",
        "description": "Practice and perform music from classical to modern music.",
        "meeting_time": "Every Thursday 4:00-6:00 PM",
        "location": "Music Hall",
        "advisor": "Ms. Llanes",
        "members": "24",
        "category": "Arts"
    },
    "science": {
        "name": "Science Club",
        "description": "Conduct experiments and expand scientific knowledge.",
        "meeting_time": "Every Friday 3:45-5:15 PM",
        "location": "Science Lab 1",
        "advisor": "Sir Lucena",
        "members": "20",
        "category": "Academic"
    },
    "literature": {
        "name": "Book Club",
        "description": "Discuss and analyze various forms of writing to promote the love for literature.",
        "meeting_time": "Every Wednesday 3:30-5:00 PM",
        "location": "Room 201",
        "advisor": "Sir Chua",
        "members": "18",
        "category": "Academic"
    }
}

def get_club_info(club_key):
    """
    Get information for a specific club
    Returns: Dictionary with club information or None if not found
    """
    return clubs.get(club_key)

def display_club_info(club_key):
    """
    Display club information in a formatted string
    Similar to the calculator output format
    """
    club = get_club_info(club_key)
    
    if not club:
        return "Club not found. Please select a valid club."
    
    info = f"{club['name']}\n\n"
    info += f"Description: {club['description']}\n"
    info += f"Meeting Time: {club['meeting_time']}\n"
    info += f"Location: {club['location']}\n"
    info += f"Advisor: {club['advisor']}\n"
    info += f"Number of Members: {club['members']}\n"
    info += f"Category: {club['category']}"
    
    return info

def get_all_clubs():
    """
    Get a list of all club names
    """
    return [club["name"] for club in clubs.values()]

def get_clubs_by_category(category):
    """
    Get all clubs in a specific category
    """
    return [club["name"] for club in clubs.values() if club["category"] == category]

# testing
def test_club_system():
    """Test the club information system"""
    print("Testing Robotics Club:")
    print(display_club_info("robotics"))
    print("\n" + "="*50 + "\n")
    
    print("All Clubs Available:")
    for club_name in get_all_clubs():
        print(f"- {club_name}")

# If running directly show a test
if __name__ == "__main__":
    test_club_system()