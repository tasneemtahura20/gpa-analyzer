from gpa_analyzer import calc_gpa, classify, what_if


def make(credits, points):
    return {"credits": credits, "points": points}


def test_calc_gpa_weighted():
    courses = [make(4, 4.0), make(2, 2.0)]
    assert round(calc_gpa(courses), 2) == 3.33


def test_empty():
    assert calc_gpa([]) == 0.0


def test_classify():
    assert classify(3.8) == "First Class"
    assert classify(1.5) == "Below passing standard"


def test_what_if():
    courses = [make(10, 3.0)]
    assert round(what_if(courses, 3.5, 10), 2) == 4.0
