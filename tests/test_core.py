from palmistry import core

def test_classify_all_four_elements():
    assert core.classify_hand_element(9.5, 10.0, 7.0)["element"] == "Earth"
    assert core.classify_hand_element(9.5, 10.0, 8.2)["element"] == "Air"
    assert core.classify_hand_element(8.0, 10.0, 7.0)["element"] == "Fire"
    assert core.classify_hand_element(8.0, 10.0, 8.2)["element"] == "Water"

def test_finger_ratios():
    res = core.finger_ratio_analysis(7.0, 7.2, 8.0, 5.5)
    assert res["index_over_ring_2d_4d"] < 0.985

def test_observations_mapping():
    res = core.analyze_palm_observations(["heart", "head"], ["jupiter", "saturn"])
    assert len(res["lines"]) == 2
    assert len(res["mounts"]) == 2
