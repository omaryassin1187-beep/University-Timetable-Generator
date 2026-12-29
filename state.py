from model import get_covered_slots

class State:
    def __init__(self, all_sessions):
        self.all_sessions = {s.id: s for s in all_sessions}
        self.assignments = {}

    def assign(self, session_id, day, start_time, room_id):
        self.assignments[session_id] = {
            "day": day,
            "start_time": start_time,
            "room_id": room_id
        }   

    def unassign(self, session_id):
        if session_id in self.assignments:
            del self.assignments[session_id]    

    def is_complete(self):
        return len(self.assignments) == len(self.all_sessions)

    def get_unassigned_sessions(self):
        return [
            s for sid, s in self.all_sessions.items()
              if sid not in self.assignments]

    def get_session_slots(self, session_id):
        if session_id not in self.assignments:
            return []
        info = self.assignments[session_id]
        session = self.all_sessions[session_id]
        return get_covered_slots(info["start_time"], session.duration) or []

    def get_day_assignments(self, day):
        result = []
        for sid, info in self.assignments.items():
            if info["day"] == day:
                result.append((self.all_sessions[sid], info))
        return result