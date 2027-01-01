
from state import State
from constraints import is_valid
import time
import tracemalloc


def select_next_session(state):
    unassigned = state.get_unassigned_sessions()

    if not unassigned:
        return None

    return unassigned[0]


def validate_problem(problem):
    required_keys = {
        "days",
        "time_slots",
        "rooms",
        "instructors",
        "sessions"
    }

    if not isinstance(problem, dict):
        raise TypeError("Problem must be a dictionary")

    missing_keys = required_keys - problem.keys()

    if missing_keys:
        raise ValueError(f"Missing problem keys: {missing_keys}")

    for key in required_keys:
        if not isinstance(problem[key], list):
            raise TypeError(
                f"Problem['{key}'] must be a list"
            )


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


def run_dfs(problem):
    validate_problem(problem)

    state = State(problem["sessions"])

    metrics = {
        "nodes_visited": 0,
        "backtrack_count": 0,
        "generated_states": 0
    }

    start_time = time.perf_counter()
    tracemalloc.start()

    success = dfs(state, problem, is_valid, metrics)

    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    end_time = time.perf_counter()

    schedule = []

    if success:
        for session_id, assignment in state.assignments.items():
            schedule.append({
                "session_id": session_id,
                "day": assignment["day"],
                "start_time": assignment["start_time"],
                "room_id": assignment["room_id"]
            })

    return {
        "success": success,
        "schedule": schedule,
        "metrics": {
            "nodes_visited": metrics["nodes_visited"],
            "generated_states": metrics["generated_states"],
            "backtrack_count": metrics["backtrack_count"],
            "execution_time": end_time - start_time,
            "current_memory_mb": current_memory / (1024 * 1024),
            "peak_memory_mb": peak_memory / (1024 * 1024)
        }
    }
