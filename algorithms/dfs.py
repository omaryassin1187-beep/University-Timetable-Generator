
from sample_data import load_sample_data
from state import State
import time
import tracemalloc

def select_next_session(state):

    unassigned = state.get_unassigned_sessions()

    if not unassigned:
        return None

    return unassigned[0]

def generate_candidates(problem, state, session, is_valid, metrics):
    candidates = []

    for day in problem["days"]:
        for start_time in problem["time_slots"]:

            start_index = problem["time_slots"].index(start_time)

            if start_index + session.duration > len(problem["time_slots"]):
                continue

            for room in problem["rooms"]:

                if is_valid(
                    problem,
                    state,
                    session,
                    day,
                    start_time,
                    room.id
                ):

                    candidate = {
                        "day": day,
                        "start_time": start_time,
                        "room_id": room.id
                    }

                    candidates.append(candidate)
                    metrics["generated_states"] += 1

    return candidates

def is_valid(problem, state, session, day, start_time, room_id):

    if session.id == "S3":
        return False

    return True


def dfs(state, problem, is_valid, metrics):

    metrics["nodes_visited"] += 1

    # Base case
    if state.is_complete():
        return True

    session = select_next_session(state)

    candidates = generate_candidates(
    problem,
    state,
    session,
    is_valid,
    metrics
)

    for candidate in candidates:

        state.assign(
            session.id,
            candidate["day"],
            candidate["start_time"],
            candidate["room_id"]
        )

        if dfs(state, problem, is_valid, metrics):
            return True

        state.unassign(session.id)
        metrics["backtrack_count"] += 1

    return False



def easy_validation(problem, state, session, day, start_time, room_id):
    return True


def medium_validation(problem, state, session, day, start_time, room_id):
    return (
        day == "Sun"
        and start_time in ["08:30", "09:30"]
    )


def hard_validation(problem, state, session, day, start_time, room_id):

    if session.id == "S6":
        return False

    return (
        day == "Sun"
        and start_time == "08:30"
    )
    
    
def run_test(problem, validator):

    state = State(problem["sessions"])

    metrics = {
        "nodes_visited": 0,
        "backtrack_count": 0,
        "generated_states": 0
    }

    start_time = time.perf_counter()

    tracemalloc.start()

    result = dfs(
        state,
        problem,
        validator,
        metrics
    )

    current_memory, peak_memory = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    end_time = time.perf_counter()

    return {
        "solution_found": result,
        "nodes_visited": metrics["nodes_visited"],
        "backtrack_count": metrics["backtrack_count"],
        "generated_states": metrics["generated_states"],
        "execution_time": end_time - start_time,
        "current_memory_mb": current_memory / (1024 * 1024),
        "peak_memory_mb": peak_memory / (1024 * 1024)
    }


if __name__ == "__main__":

    original_problem = load_sample_data()

    # Easy: 2 sessions
    easy_problem = original_problem.copy()
    easy_problem["sessions"] = original_problem["sessions"][:2]

    # Medium: 4 sessions
    medium_problem = original_problem.copy()
    medium_problem["sessions"] = original_problem["sessions"][:4]

    # Hard: 6 sessions
    hard_problem = original_problem.copy()
    hard_problem["sessions"] = original_problem["sessions"][:6]

    tests = [
        ("Easy", easy_problem, easy_validation),
        ("Medium", medium_problem, medium_validation),
        ("Hard", hard_problem, hard_validation)
    ]

    for name, problem, validator in tests:

        result = run_test(problem, validator)

        print("\n==========", name, "==========")

        print("Solution found:", result["solution_found"])
        print("Nodes visited:", result["nodes_visited"])
        print("Generated states:", result["generated_states"])
        print("Backtrack count:", result["backtrack_count"])

        print(
            "Execution time:",
            result["execution_time"],
            "seconds"
        )

        print(
            "Current memory:",
            result["current_memory_mb"],
            "MB"
        )

        print(
            "Peak memory:",
            result["peak_memory_mb"],
            "MB"
        )