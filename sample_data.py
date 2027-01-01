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
        Room("Hall_2", "hall", mandatory = [
           { "day": "Sun", "from": "08:30", "to": "17:30"},
           {"day": "Tue", "from": "08:30", "to": "17:30"},
        ])
    ]

    instructors = [
        Instructor("inst_1", "Dr. Basel", "lecturer", mandatory = [
            {"day": "Sun", "from": "08:30", "to": "14:30"},
            {"day": "Tue", "from": "08:30", "to": "14:30"}
        ]),
        Instructor("inst_2", "Eng. Nour", "lab_engineer", mandatory = [
            {"day": "Sun", "from": "10:30", "to": "17:30"},
            {"day": "Tue", "from": "08:30", "to": "17:30"}
        ]),
        Instructor("inst_3", "Eng. Omar", "lab_engineer", mandatory = [
            {"day": "Sun", "from": "08:30", "to": "17:30"},
            {"day": "Tue", "from": "08:30", "to": "17:30"}
        ]),
        Instructor("inst_4", "Dr. Sami", "lecturer", mandatory = [
            {"day": "Sun", "from": "08:30", "to": "17:30"}, 
            {"day": "Tue", "from": "08:30", "to": "17:30"}]),
    ]

    sessions = [
        Session("S1", "Search Algorithms", "theory", ["Y4_AI", "Y4_SE"], "inst_1", 2),
        Session("S2", "Search Algorithms", "lab", ["Y4_AI_G1"], "inst_2", 2),
        Session("S3", "Search Algorithms", "lab", ["Y4_SE_G1"], "inst_3", 2),

        Session("S4", "Neural Networks", "theory", ["Y4_AI"], "inst_1", 2),
        Session("S5", "Neural Networks", "lab", ["Y4_AI_G1"], "inst_2", 2),

        Session("S6", "Deep Learning", "theory", ["Y5_AI"], "inst_4", 2),
        Session("S7", "Deep Learning", "lab", ["Y5_AI_G1"], "inst_3", 2)
    ]

    return {
    "days": days,
    "time_slots": time_slots,
    "group_to_target": group_to_target,
    "rooms": rooms,
    "instructors": instructors,
    "sessions": sessions
}
    
    
    



def create_test_data():

    # ==================================
    # 1. Performance Test Data
    # ==================================

    all_days = days

    # ---------- Rooms ----------

    rooms = [

        Room(
            "Hall_1",
            "hall",
            mandatory=[
                {"day": day, "from": "08:30", "to": "17:30"}
                for day in all_days
            ]
        ),

        Room(
            "Hall_2",
            "hall",
            mandatory=[
                {"day": day, "from": "09:30", "to": "16:30"}
                for day in ["Mon", "Tue", "Wed", "Thu"]
            ]
        ),

        Room(
            "Lab_1",
            "lab",
            mandatory=[
                {"day": day, "from": "08:30", "to": "17:30"}
                for day in all_days
            ]
        ),

        Room(
            "Lab_2",
            "lab",
            mandatory=[
                {"day": day, "from": "10:30", "to": "17:30"}
                for day in ["Mon", "Tue", "Wed", "Thu"]
            ]
        )
    ]

    # ---------- Instructors ----------

    instructors = [

        Instructor(
            "inst_1",
            "Dr. Basel",
            "lecturer",
            mandatory=[
                {"day": day, "from": "08:30", "to": "17:30"}
                for day in all_days
            ]
        ),

        Instructor(
            "inst_2",
            "Dr. Nour",
            "lecturer",
            mandatory=[
                {"day": "Sun", "from": "08:30", "to": "11:30"}
            ]
        ),

        Instructor(
            "inst_3",
            "Eng. Omar",
            "lab_engineer",
            mandatory=[
                {"day": day, "from": "08:30", "to": "17:30"}
                for day in all_days
            ]
        ),

        Instructor(
            "inst_4",
            "Dr. Ahmad",
            "lecturer",
            mandatory=[
                {"day": day, "from": "08:30", "to": "16:30"}
                for day in ["Mon", "Wed", "Thu"]
            ]
        ),

        Instructor(
            "inst_5",
            "Eng. Sara",
            "lab_engineer",
            mandatory=[
                {"day": day, "from": "10:30", "to": "17:30"}
                for day in ["Tue", "Thu"]
            ]
        ),

        Instructor(
            "inst_6",
            "Dr. Rami",
            "lecturer",
            mandatory=[
                {"day": day, "from": "08:30", "to": "14:30"}
                for day in ["Sun", "Tue", "Thu"]
            ]
        ),

        Instructor(
            "inst_7",
            "Eng. Lina",
            "lab_engineer",
            mandatory=[
                {"day": day, "from": "09:30", "to": "17:30"}
                for day in ["Sun", "Wed", "Thu"]
            ]
        ),

        Instructor(
            "inst_8",
            "Dr. Hani",
            "lecturer",
            mandatory=[
                {"day": day, "from": "10:30", "to": "17:30"}
                for day in ["Mon", "Tue", "Wed", "Thu"]
            ]
        ),

        Instructor(
            "inst_9",
            "Eng. Khaled",
            "lab_engineer",
            mandatory=[
                {"day": day, "from": "08:30", "to": "17:30"}
                for day in ["Mon", "Tue"]
            ]
        ),

        Instructor(
            "inst_10",
            "Dr. Yara",
            "lecturer",
            mandatory=[
                {"day": day, "from": "08:30", "to": "17:30"}
                for day in ["Sun", "Mon", "Thu"]
            ]
        ),

        Instructor(
            "inst_11",
            "Eng. Tarek",
            "lab_engineer",
            mandatory=[
                {"day": day, "from": "09:30", "to": "17:30"}
                for day in ["Tue", "Wed", "Thu"]
            ]
        ),

        Instructor(
            "inst_12",
            "Dr. Maya",
            "lecturer",
            mandatory=[
                {"day": day, "from": "10:30", "to": "17:30"}
                for day in ["Sun", "Tue", "Wed"]
            ]
        )
    ]

    # ---------- Sessions ----------

    sessions = [

        # ==================================
        # Fourth Year
        # ==================================

        # S1: Common subject for all departments in Y4
        Session(
            "S1",
            "Search Algorithms",
            "theory",
            ["Y4_AI", "Y4_SE", "Y4_NW"],
            "inst_1",
            2
        ),

        # S2: Specialized subject for Y4 AI
        Session(
            "S2",
            "Machine Learning",
            "theory",
            ["Y4_AI"],
            "inst_2",
            3
        ),

        # S3: Lab for a specific group
        Session(
            "S3",
            "Search Algorithms Lab",
            "lab",
            ["Y4_AI_G1"],
            "inst_3",
            2
        ),

        # S4: Common subject for AI and SE
        Session(
            "S4",
            "Artificial Intelligence",
            "theory",
            ["Y4_AI", "Y4_SE"],
            "inst_4",
            2
        ),

        # S5: Lab for a specific SE group
        Session(
            "S5",
            "Programming Lab",
            "lab",
            ["Y4_SE_G1"],
            "inst_5",
            3
        ),

        # ==================================
        # Fifth Year
        # ==================================

        # S6: Specialized subject for Y5 NW
        Session(
            "S6",
            "Database Systems",
            "theory",
            ["Y5_NW"],
            "inst_6",
            2
        ),

        # S7: Lab for a specific Y5 AI group
        Session(
            "S7",
            "Network Lab",
            "lab",
            ["Y5_AI_G2"],
            "inst_7",
            2
        ),

        # S8: Common subject for AI and SE in Y5
        Session(
            "S8",
            "Software Engineering",
            "theory",
            ["Y5_AI", "Y5_SE"],
            "inst_8",
            2
        ),

        # S9: Lab for a specific Y5 NW group
        Session(
            "S9",
            "Network Programming Lab",
            "lab",
            ["Y5_NW_G1"],
            "inst_9",
            3
        ),

        # S10: Specialized subject for Y5 SE
        Session(
            "S10",
            "Operating Systems",
            "theory",
            ["Y5_SE"],
            "inst_10",
            2
        ),

        # S11: Lab for another Y5 SE group
        Session(
            "S11",
            "Software Testing Lab",
            "lab",
            ["Y5_SE_G2"],
            "inst_11",
            2
        ),

        # S12: Common subject for NW in both years
        Session(
            "S12",
            "Computer Networks",
            "theory",
            ["Y4_NW", "Y5_NW"],
            "inst_12",
            3
        )
    ]

    performance_problem = {
        "days": days,
        "time_slots": time_slots,
        "rooms": rooms,
        "instructors": instructors,
        "sessions": sessions
    }

    # ==================================
    # 2. Backtracking Test Data
    # ==================================

    backtracking_rooms = [

        Room(
            "Hall_1",
            "hall",
            mandatory=[
                {
                    "day": "Sun",
                    "from": "08:30",
                    "to": "17:30"
                }
            ]
        )
    ]

    backtracking_instructors = [

        Instructor(
            "inst_1",
            "Dr. Basel",
            "lecturer",
            mandatory=[
                {
                    "day": "Sun",
                    "from": "08:30",
                    "to": "17:30"
                }
            ]
        ),

        Instructor(
            "inst_2",
            "Dr. Nour",
            "lecturer",
            mandatory=[
                {
                    "day": "Sun",
                    "from": "08:30",
                    "to": "11:30"
                }
            ]
        )
    ]

    backtracking_sessions = [

        Session(
            "S1",
            "Subject A",
            "theory",
            ["Y4_AI"],
            "inst_1",
            2
        ),

        Session(
            "S2",
            "Subject B",
            "theory",
            ["Y4_AI"],
            "inst_2",
            3
        )
    ]

    backtracking_problem = {
        "days": ["Sun"],
        "time_slots": time_slots,
        "rooms": backtracking_rooms,
        "instructors": backtracking_instructors,
        "sessions": backtracking_sessions
    }

    return {
        "performance": performance_problem,
        "backtracking": backtracking_problem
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





