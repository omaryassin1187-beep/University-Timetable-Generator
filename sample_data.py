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

        # Theory halls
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

        # Laboratories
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

        # S1: Flexible lecturer
        Instructor(
            "inst_1",
            "Dr. Basel",
            "lecturer",
            mandatory=[
                {"day": day, "from": "08:30", "to": "17:30"}
                for day in all_days
            ]
        ),

        # S2: Highly constrained lecturer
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

        # AI Department

        Session(
            "S1",
            "Search Algorithms",
            "theory",
            "AI",
            "inst_1",
            2
        ),

        Session(
            "S2",
            "Machine Learning",
            "theory",
            "AI",
            "inst_2",
            3
        ),

        Session(
            "S3",
            "Search Algorithms Lab",
            "lab",
            "AI_G1",
            "inst_3",
            2
        ),

        Session(
            "S4",
            "Artificial Intelligence",
            "theory",
            "SE",
            "inst_4",
            2
        ),

        # SE Department

        Session(
            "S5",
            "Programming Lab",
            "lab",
            "SE_G1",
            "inst_5",
            3
        ),

        Session(
            "S6",
            "Database Systems",
            "theory",
            "NW",
            "inst_6",
            2
        ),

        # NW Department

        Session(
            "S7",
            "Network Lab",
            "lab",
            "AI_G2",
            "inst_7",
            2
        ),

        Session(
            "S8",
            "Software Engineering",
            "theory",
            "AI",
            "inst_8",
            2
        ),

        Session(
            "S9",
            "Network Programming Lab",
            "lab",
            "NW_G1",
            "inst_9",
            3
        ),

        Session(
            "S10",
            "Operating Systems",
            "theory",
            "SE",
            "inst_10",
            2
        ),

        Session(
            "S11",
            "Software Testing Lab",
            "lab",
            "SE_G2",
            "inst_11",
            2
        ),

        Session(
            "S12",
            "Computer Networks",
            "theory",
            "NW",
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
            "AI",
            "inst_1",
            2
        ),

        Session(
            "S2",
            "Subject B",
            "theory",
            "AI",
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


    # ==================================
    # 1. Performance Test Data
    # ==================================

    rooms = [
        Room(
            "Hall_1",
            "hall",
            mandatory=[
                {
                    "day": day,
                    "from": "08:30",
                    "to": "17:30"
                }
                for day in days
            ]
        )
    ]

    instructors = []
    sessions = []

    departments = ["AI", "SE", "NW"]

    for i in range(1, 13):

        instructors.append(
            Instructor(
                f"inst_{i}",
                f"Instructor {i}",
                "lecturer",
                mandatory=[
                    {
                        "day": day,
                        "from": "08:30",
                        "to": "17:30"
                    }
                    for day in days
                ]
            )
        )

        sessions.append(
            Session(
                f"S{i}",
                f"Subject {i}",
                "theory",
                departments[(i - 1) % len(departments)],
                f"inst_{i}",
                2
            )
        )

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
            "AI",
            "inst_1",
            2
        ),

        Session(
            "S2",
            "Subject B",
            "theory",
            "AI",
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


    # ==================================
    # 1. Performance Test Data
    # ==================================

    rooms = [
        Room(
            "Hall_1",
            "hall",
            mandatory=[
                {
                    "day": day,
                    "from": "08:30",
                    "to": "17:30"
                }
                for day in days
            ]
        )
    ]

    instructors = []

    sessions = []

    for i in range(1, 13):

        instructors.append(
            Instructor(
                f"inst_{i}",
                f"Instructor {i}",
                "lecturer",
                mandatory=[
                    {
                        "day": day,
                        "from": "08:30",
                        "to": "17:30"
                    }
                    for day in days
                ]
            )
        )

        sessions.append(
            Session(
                f"S{i}",
                f"Subject {i}",
                "theory",
                f"Group_{i}",
                f"inst_{i}",
                2
            )
        )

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
            "AI",
            "inst_1",
            2
        ),

        Session(
            "S2",
            "Subject B",
            "theory",
            "AI",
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





