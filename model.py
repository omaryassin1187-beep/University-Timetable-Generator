days = ["Sun","Mon", "Tue", "Wed", "Thu"]

time_slots = ["08:30", "09:30", "10:30", "11:30",
            "12:30", "13:30", "14:30", "15:30", "16:30"]

group_to_target = {
    "Y4_AI_G1": "Y4_AI", "Y4_AI_G2": "Y4_AI", "Y4_AI_G3": "Y4_AI", "Y4_AI_G4": "Y4_AI", "Y4_AI_G5": "Y4_AI",
    "Y4_AI_G6": "Y4_AI", "Y4_AI_G7": "Y4_AI", "Y4_AI_G8": "Y4_AI", "Y4_AI_G9": "Y4_AI", "Y4_AI_G10": "Y4_AI",
    "Y4_SE_G1": "Y4_SE", "Y4_SE_G2": "Y4_SE", "Y4_SE_G3": "Y4_SE", "Y4_SE_G4": "Y4_SE",
    "Y4_SE_G5": "Y4_SE", "Y4_SE_G6": "Y4_SE", "Y4_SE_G7": "Y4_SE", "Y4_SE_G8": "Y4_SE",
    "Y4_NW_G1": "Y4_NW", "Y4_NW_G2": "Y4_NW",

    "Y5_AI_G1": "Y5_AI", "Y5_AI_G2": "Y5_AI",
    "Y5_SE_G1": "Y5_SE", "Y5_SE_G2": "Y5_SE", 
    "Y5_NW_G1": "Y5_NW", "Y5_NW_G2": "Y5_NW",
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
    def __init__(self, session_id, course_name, kind, targets, instructor_id, duration):
        self.id = session_id
        self.course_name = course_name
        self.kind = kind               
        self.targets = targets if isinstance(targets,list) else [targets]           
        self.instructor_id = instructor_id
        self.duration = duration        