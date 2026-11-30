from bill import calculate_total

def test_total():
    assert calculate_total(2000, 1500, 10000, 2500, 1000) == 17000

def test_zero():
    assert calculate_total(0, 0, 0, 0, 0) == 0

def test_small():
    assert calculate_total(100, 200, 300, 400, 500) == 1500