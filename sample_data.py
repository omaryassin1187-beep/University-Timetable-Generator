from model import days, time_slots, group_to_target, Room, Instructor, Session
from state import State

def load_sample_data():
    rooms = [
        Room("Hall_1", "hall", mandatory = [
            {"day": "Sun", "from": "08:30", "to": "17:30"},
            {"day": "Tue", "from": "08:30", "to": "17:30"},
        ]),
        Room("Lab_1", "lab", mandatory = [
            {"day": "Sun", "from": "08:30", "to": "17:30"},
            {"day": "Tue", "from": "08:30", "to": "17:30"},
        ]),
        Room("Lab_2", "lab", mandatory = [
            {"day": "Sun", "from": "08:30", "to": "17:30"},
            {"day": "Tue", "from": "08:30", "to": "17:30"},
        ]),
    ]

    instructors = [
        Instructor("inst_1", "Dr. Basel", "lecturer", mandatory=[
            {"day": "Sun", "from": "08:30", "to": "14:30"},
            {"day": "Tue", "from": "08:30", "to": "14:30"}
        ]),
        Instructor("inst_2", "Eng. Nour", "lab_engineer", mandatory=[
            {"day": "Sun", "from": "10:30", "to": "17:30"},
            {"day": "Tue", "from": "08:30", "to": "17:30"}
        ]),
        Instructor("inst_3", "Eng. Omar", "lab_engineer", mandatory=[
            {"day": "Sun", "from": "08:30", "to": "17:30"},
            {"day": "Tue", "from": "08:30", "to": "17:30"}
        ])
    ]

    sessions = [
        Session("S1", "Search Algorithms", "theory", "AI", "inst_1", 2),
        Session("S2", "Search Algorithms", "lab", "AI_G1", "inst_2", 2),
        Session("S3", "Search Algorithms", "lab", "AI_G2", "inst_3", 2),

        Session("S4", "Machine Learning", "theory", "AI", "inst_1", 2),
        Session("S5", "Machine Learning", "lab", "AI_G1", "inst_2", 2),
        Session("S6", "Machine Learning", "lab", "AI_G2", "inst_3", 2)
    ]

    return {
    "days": days,
    "time_slots": time_slots,
    "rooms": rooms,
    "instructors": instructors,
    "sessions": sessions
}

if __name__ == "__main__":
    data = load_sample_data()
    state = State(data["sessions"])

    print("Initial complete ?", state.is_complete())

        # تجربة إضافة جلسة
    state.assign("S1", "Sun", "08:30", "Hall_1")
    print("Assigned S1:", state.assignments["S1"])
    print("Covered slots for S1:", state.get_session_slots("S1"))
    print("Complete after S1?", state.is_complete())  

        # تجربة التراجع (حذف الجلسة)
    state.unassign("S1")
    print("Assigned after unassign:", state.assignments)





