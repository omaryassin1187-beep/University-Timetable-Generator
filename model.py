days = ["Sun","Mon", "Tue", "Wed", "Thu"]

time_slots = ["08:30", "09:30", "10:30", "11:30",
              "12:30", "13:30", "14:30", "15:30", "16:30", "17:30"]

group_to_target = {
    "AI_G1": "AI", "AI_G2": "AI", "AI_G3": "AI", "AI_G4": "AI", "AI_G5": "AI",
    "AI_G6": "AI", "AI_G7": "AI", "AI_G8": "AI", "AI_G9": "AI", "AI_G10": "AI",
    "SE_G1": "SE", "SE_G2": "SE", "SE_G3": "SE", "SE_G4": "SE",
    "SE_G5": "SE", "SE_G6": "SE", "SE_G7": "SE", "SE_G8": "SE",
    "NW_G1": "NW", "NW_G2": "NW"
}

def slot_index(time_str):
    return time_slots.index(time_str) 

def get_covered_slots(start_time, duration):
    idx = slot_index(start_time)
    if idx + duration > len(time_slots):
        return None
    return time_slots[ idx : idx + duration] 

class Room:
    def __init__(self, room_id, room_type, mandatory=None):
        self.id = room_id
        self.type = room_type         
        self.mandatory = mandatory if mandatory is not None else []

class Instructor:
    def __init__(self, inst_id, name, role, mandatory=None, preferences=None):
        self.id = inst_id
        self.name = name
        self.role = role              
        self.mandatory = mandatory if mandatory is not None else []
        self.preferences = preferences if preferences is not None else []        

class Session:
    def __init__(self, session_id, course_name, kind, target, instructor_id, duration):
        self.id = session_id
        self.course_name = course_name
        self.kind = kind               
        self.target = target           
        self.instructor_id = instructor_id
        self.duration = duration        