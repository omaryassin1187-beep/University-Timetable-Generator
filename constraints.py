
from model import group_to_target, get_covered_slots


def get_room_by_id(problem, room_id):
    for room in problem["rooms"]:
        if room.id == room_id:
            return room
    return None


def get_instructor_by_id(problem, instructor_id):
    for instructor in problem["instructors"]:
        if instructor.id == instructor_id:
            return instructor
    return None


def get_target_groups(targets):

    groups = set()

    for target in targets:

        if target in group_to_target:
            # Target is a specific group, such as Y4_AI_G1
            groups.add(target)

        elif target in group_to_target.values():
            # Target is a department, such as Y4_AI
            groups.update(
                group
                for group, department in group_to_target.items()
                if department == target
            )

        else:
            return set()

    return groups


def is_valid_target(session):

    if not isinstance(session.targets, list):
        return False

    if not session.targets:
        return False

    if session.kind == "theory":

        departments = set(group_to_target.values())

        return all(
            target in departments
            for target in session.targets
        )

    if session.kind == "lab":

        return all(
            target in group_to_target
            for target in session.targets
        )

    return False


def _time_to_index(time_str, time_slots):
    if time_str in time_slots:
        return time_slots.index(time_str)

    if time_str == "17:30":
        return len(time_slots)

    return None


def _is_session_already_assigned(state, session_id):
    return session_id in state.assignments


def is_valid_time(problem, day, start_time, duration):
    if day not in problem["days"]:
        return False

    if start_time not in problem["time_slots"]:
        return False

    if duration not in (2, 3):
        return False

    covered_slots = get_covered_slots(start_time, duration)

    if covered_slots is None:
        return False

    if len(covered_slots) != duration:
        return False

    return True


def is_within_mandatory(
    mandatory_list,
    day,
    start_time,
    duration,
    time_slots
):
    if not mandatory_list:
        return False

    start_idx = _time_to_index(start_time, time_slots)

    if start_idx is None:
        return False

    end_idx = start_idx + duration

    for interval in mandatory_list:
        if interval["day"] != day:
            continue

        avail_start = _time_to_index(
            interval["from"],
            time_slots
        )

        avail_end = _time_to_index(
            interval["to"],
            time_slots
        )

        if avail_start is None or avail_end is None:
            continue

        if avail_start >= avail_end:
            continue

        if start_idx >= avail_start and end_idx <= avail_end:
            return True

    return False


def is_room_type_compatible(session, room):
    if session.kind == "theory":
        return room.type == "hall"

    if session.kind == "lab":
        return room.type == "lab"

    return False


# NEW: Check instructor type compatibility with session type
def is_instructor_type_compatible(session, instructor):
    if session.kind == "theory":
        return instructor.role == "lecturer"

    if session.kind == "lab":
        return instructor.role == "lab_engineer"

    return False


def has_room_conflict(state, session_id, day, new_slots, room_id):
    for other_session, info in state.get_day_assignments(day):
        if other_session.id == session_id:
            continue

        if info["room_id"] != room_id:
            continue

        other_slots = set(
            state.get_session_slots(other_session.id)
        )

        if not other_slots.isdisjoint(new_slots):
            return True

    return False


def has_instructor_conflict(
    state,
    session_id,
    day,
    new_slots,
    instructor_id
):
    for other_session, _ in state.get_day_assignments(day):
        if other_session.id == session_id:
            continue

        if other_session.instructor_id != instructor_id:
            continue

        other_slots = set(
            state.get_session_slots(other_session.id)
        )

        if not other_slots.isdisjoint(new_slots):
            return True

    return False


def has_group_conflict(
    state,
    session_id,
    day,
    new_slots,
    session_targets
):

    new_groups = get_target_groups(session_targets)

    if not new_groups:
        return True

    for other_session, _ in state.get_day_assignments(day):

        if other_session.id == session_id:
            continue

        other_groups = get_target_groups(
            other_session.targets
        )

        if not other_groups:
            return True

        # No shared student groups
        if new_groups.isdisjoint(other_groups):
            continue

        other_slots = set(
            state.get_session_slots(other_session.id)
        )

        # Shared groups and overlapping time
        if not other_slots.isdisjoint(new_slots):
            return True

    return False


def is_valid(problem, state, session, day, start_time, room_id):

    # 1. Check time validity
    if not is_valid_time(
        problem,
        day,
        start_time,
        session.duration
    ):
        return False

    # 2. Check session existence
    if session.id not in state.all_sessions:
        return False

    # 3. Check if session is already assigned
    if _is_session_already_assigned(state, session.id):
        return False

    # 4. Check target validity
    if not is_valid_target(session):
        return False

    # 5. Get room and instructor
    room = get_room_by_id(problem, room_id)

    instructor = get_instructor_by_id(
        problem,
        session.instructor_id
    )

    if room is None or instructor is None:
        return False

    # 6. Check room type compatibility
    if not is_room_type_compatible(session, room):
        return False

    # 7. Check instructor type compatibility (NEW)
    if not is_instructor_type_compatible(session, instructor):
        return False

    time_slots = problem["time_slots"]

    # 8. Check room availability
    if not is_within_mandatory(
        room.mandatory,
        day,
        start_time,
        session.duration,
        time_slots
    ):
        return False

    # 9. Check instructor availability
    if not is_within_mandatory(
        instructor.mandatory,
        day,
        start_time,
        session.duration,
        time_slots
    ):
        return False

    # 10. Get covered time slots
    covered_slots = get_covered_slots(
        start_time,
        session.duration
    )

    if covered_slots is None:
        return False

    new_slots = set(covered_slots)

    # 11. Check room conflict
    if has_room_conflict(
        state,
        session.id,
        day,
        new_slots,
        room_id
    ):
        return False

    # 12. Check instructor conflict
    if has_instructor_conflict(
        state,
        session.id,
        day,
        new_slots,
        session.instructor_id
    ):
        return False

    # 13. Check group conflict
    if has_group_conflict(
        state,
        session.id,
        day,
        new_slots,
        session.targets
    ):
        return False

    return True
