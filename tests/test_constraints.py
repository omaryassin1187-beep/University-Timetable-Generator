import copy
import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from model import Instructor
from sample_data import load_sample_data
from state import State
from constraints import is_valid


def make_isolated_env(base_data):
    data = copy.deepcopy(base_data)
    state = State(data["sessions"])
    return data, state


def _add_instructor(data, inst_id, name, role, day="Sun", start="08:30", end="17:30"):
    data["instructors"].append(
        Instructor(
            inst_id,
            name,
            role,
            mandatory=[{"day": day, "from": start, "to": end}],
        )
    )


def _find_room(data, room_id):
    return next((r for r in data["rooms"] if r.id == room_id), None)


def _find_instructor(data, inst_id):
    return next((i for i in data["instructors"] if i.id == inst_id), None)


def run_tests():
    data = load_sample_data()
    state = State(data["sessions"])

    # 1. جدولة صالحة لجلسة نظرية S1
    s1 = state.all_sessions["S1"]
    assert is_valid(data, state, s1, "Sun", "08:30", "Hall_1") is True
    state.assign("S1", "Sun", "08:30", "Hall_1")
    print("[PASS] 01 - valid theory assignment")

    # 2. تعارض عام (مدرّس + قاعة + فئة) مع S4
    s4 = state.all_sessions["S4"]
    assert is_valid(data, state, s4, "Sun", "08:30", "Hall_1") is False
    print("[PASS] 02 - general conflict")

    # 3. نوع قاعة خاطئ (عملي S2 في مدرج Hall_1)
    s2 = state.all_sessions["S2"]
    assert is_valid(data, state, s2, "Sun", "10:30", "Hall_1") is False
    print("[PASS] 03 - invalid room type")

    # 4. جدولة صالحة لجلسة عملي S2 في Lab_1
    assert is_valid(data, state, s2, "Sun", "10:30", "Lab_1") is True
    state.assign("S2", "Sun", "10:30", "Lab_1")
    print("[PASS] 04 - valid lab assignment")

    # 5. تعارض فئة طلابية (S5 لـ AI_G1) في مخبر آخر Lab_2 بنفس الوقت
    s5 = state.all_sessions["S5"]
    assert is_valid(data, state, s5, "Sun", "10:30", "Lab_2") is False
    print("[PASS] 05 - student group conflict")

    # 6. منع إعادة جدولة جلسة موزعة مسبقاً
    assert is_valid(data, state, s1, "Tue", "08:30", "Hall_1") is False
    print("[PASS] 06 - already assigned session rejected")

    # 7. خارج أوقات توفر المدرّس
    assert is_valid(data, state, s4, "Sun", "16:30", "Hall_1") is False
    print("[PASS] 07 - outside instructor availability")

    # 8. يوم غير موجود
    assert is_valid(data, state, s4, "Fri", "08:30", "Hall_1") is False
    print("[PASS] 08 - invalid day")

    # --- اختبارات مستقلة مع فحص نفي ---

    # 9. تعارض القاعة وحده
    iso_data, iso_state = make_isolated_env(data)
    base_s1 = iso_state.all_sessions["S1"]
    iso_state.assign("S1", "Sun", "08:30", "Hall_1")
    _add_instructor(iso_data, "inst_other", "Dr. Other", "lecturer")

    other_theory = copy.copy(base_s1)
    other_theory.id = "S_ROOM_TEST"
    other_theory.instructor_id = "inst_other"
    other_theory.target = "SE"
    iso_state.all_sessions[other_theory.id] = other_theory

    hall_2 = _find_room(iso_data, "Hall_2")
    if hall_2 is not None:
        hall_2.mandatory = [{"day": "Sun", "from": "08:30", "to": "17:30"}]
        assert is_valid(iso_data, iso_state, other_theory, "Sun", "08:30", "Hall_2") is True
    assert is_valid(iso_data, iso_state, other_theory, "Sun", "08:30", "Hall_1") is False
    print("[PASS] 09 - isolated room conflict")

    # 9b. تعارض المدرّس وحده (تعريف مستقل لـ Hall_2)
    iso_data, iso_state = make_isolated_env(data)
    s1_inst_id = iso_state.all_sessions["S1"].instructor_id
    iso_state.assign("S1", "Sun", "08:30", "Hall_1")
    inst_s1 = _find_instructor(iso_data, s1_inst_id)
    assert inst_s1 is not None
    inst_s1.mandatory = [{"day": "Sun", "from": "08:30", "to": "17:30"}]

    same_inst_session = copy.copy(iso_state.all_sessions["S1"])
    same_inst_session.id = "S_INST_CONFLICT"
    same_inst_session.target = "SE"
    iso_state.all_sessions[same_inst_session.id] = same_inst_session

    hall_2 = _find_room(iso_data, "Hall_2")
    if hall_2 is not None:
        hall_2.mandatory = [{"day": "Sun", "from": "08:30", "to": "17:30"}]
        assert is_valid(iso_data, iso_state, same_inst_session, "Sun", "08:30", "Hall_2") is False
    print("[PASS] 09b - isolated instructor conflict")

    # 10. مجموعتان عمليتان مختلفتان بالتوازي
    iso_data, iso_state = make_isolated_env(data)
    base_lab = iso_state.all_sessions["S2"]
    iso_state.assign("S2", "Sun", "10:30", "Lab_1")
    _add_instructor(iso_data, "inst_lab_other", "Eng. Lab Other", "lab_engineer")
    lab2 = _find_room(iso_data, "Lab_2")
    assert lab2 is not None
    lab2.mandatory = [{"day": "Sun", "from": "08:30", "to": "17:30"}]

    other_lab = copy.copy(base_lab)
    other_lab.id = "S_LAB_TEST"
    other_lab.instructor_id = "inst_lab_other"
    other_lab.target = "AI_G2"
    iso_state.all_sessions[other_lab.id] = other_lab
    assert is_valid(iso_data, iso_state, other_lab, "Sun", "10:30", "Lab_2") is True
    print("[PASS] 10 - parallel distinct lab groups")

    # 11. تعارض محاضرة نظرية (AI) مع مجموعة عملية (AI_G1)
    iso_data, iso_state = make_isolated_env(data)
    iso_state.assign("S2", "Sun", "10:30", "Lab_1")
    _add_instructor(iso_data, "inst_theory_ai", "Dr. Theory AI", "lecturer")

    room_hall = _find_room(iso_data, "Hall_1")
    assert room_hall is not None
    room_hall.mandatory = [
        {"day": "Sun", "from": "08:30", "to": "17:30"},
        {"day": "Tue", "from": "08:30", "to": "17:30"},
    ]

    inst_theory = _find_instructor(iso_data, "inst_theory_ai")
    assert inst_theory is not None
    inst_theory.mandatory = [
        {"day": "Sun", "from": "08:30", "to": "17:30"},
        {"day": "Tue", "from": "08:30", "to": "17:30"},
    ]

    theory_ai = copy.copy(iso_state.all_sessions["S1"])
    theory_ai.id = "S_THEORY_AI"
    theory_ai.instructor_id = "inst_theory_ai"
    theory_ai.target = "AI"
    iso_state.all_sessions[theory_ai.id] = theory_ai

    assert is_valid(iso_data, iso_state, theory_ai, "Tue", "10:30", "Hall_1") is True
    assert is_valid(iso_data, iso_state, theory_ai, "Sun", "10:30", "Hall_1") is False
    print("[PASS] 11 - theory vs lab student overlap")

    # 12. حدود نهاية الدوام (مدة 3 ساعات)
    iso_data, iso_state = make_isolated_env(data)
    room_hall = _find_room(iso_data, "Hall_1")
    inst_s1 = _find_instructor(iso_data, iso_state.all_sessions["S1"].instructor_id)
    assert room_hall is not None and inst_s1 is not None
    room_hall.mandatory = [{"day": "Sun", "from": "08:30", "to": "17:30"}]
    inst_s1.mandatory = [{"day": "Sun", "from": "08:30", "to": "17:30"}]

    s_3h = copy.copy(iso_state.all_sessions["S1"])
    s_3h.id = "S_3H"
    s_3h.duration = 3
    iso_state.all_sessions[s_3h.id] = s_3h

    assert is_valid(iso_data, iso_state, s_3h, "Sun", "14:30", "Hall_1") is True
    assert is_valid(iso_data, iso_state, s_3h, "Sun", "15:30", "Hall_1") is False
    print("[PASS] 12 - end-of-day duration boundary")

    # 13. توفر القاعة مقابل توفر المدرّس
    iso_data, iso_state = make_isolated_env(data)
    room_hall = _find_room(iso_data, "Hall_1")
    inst_s1 = _find_instructor(iso_data, iso_state.all_sessions["S1"].instructor_id)
    assert room_hall is not None and inst_s1 is not None
    room_hall.mandatory = [{"day": "Sun", "from": "08:30", "to": "17:30"}]
    inst_s1.mandatory = [{"day": "Mon", "from": "08:30", "to": "17:30"}]

    assert is_valid(
        iso_data, iso_state, iso_state.all_sessions["S1"],
        "Mon", "08:30", "Hall_1"
    ) is False
    print("[PASS] 13 - room availability mismatch")

    # 14. تداخل جزئي للساعات
    iso_data, iso_state = make_isolated_env(data)
    iso_state.assign("S1", "Sun", "08:30", "Hall_1")
    _add_instructor(iso_data, "inst_overlap", "Dr. Overlap", "lecturer")
    room_hall = _find_room(iso_data, "Hall_1")
    assert room_hall is not None
    room_hall.mandatory = [{"day": "Sun", "from": "08:30", "to": "17:30"}]

    overlap_s = copy.copy(iso_state.all_sessions["S1"])
    overlap_s.id = "S_OVERLAP"
    overlap_s.instructor_id = "inst_overlap"
    overlap_s.target = "SE"
    iso_state.all_sessions[overlap_s.id] = overlap_s

    assert is_valid(iso_data, iso_state, overlap_s, "Sun", "09:30", "Hall_1") is False
    print("[PASS] 14 - partial time overlap")

    # 15. منع المهندس من إعطاء جلسة نظرية
    iso_data, iso_state = make_isolated_env(data)

    theory_session = copy.copy(iso_state.all_sessions["S1"])
    theory_session.id = "S_THEORY_WRONG_INSTRUCTOR"
    theory_session.instructor_id = "inst_2"  # Eng. Nour (lab_engineer)

    iso_state.all_sessions[theory_session.id] = theory_session

    assert is_valid(
        iso_data,
        iso_state,
        theory_session,
        "Sun",
        "10:30",
        "Hall_1"
    ) is False

    print("[PASS] 15 - lab engineer cannot teach theory")


    print("All constraint tests passed!")


if __name__ == "__main__":
    run_tests()