from monitor import StaleDetector

def test_no_data_yet():
    detector = StaleDetector()
    result = detector.is_stale(100.0)
    assert result == False

def test_fresh_data():
    detector = StaleDetector()
    detector.update(10.0)
    result = detector.is_stale(12.0)
    assert result == False


def test_exactly_at_timeout():
    detector = StaleDetector()
    detector.update(10.0)
    result = detector.is_stale(13.0)
    assert result == False


def test_just_past_timeout():
    detector = StaleDetector()
    detector.update(10.0)
    result = detector.is_stale(13.1)
    assert result == True


def test_recovery():
    detector = StaleDetector()
    detector.update(10.0)
    detector.update(14.0)
    result = detector.is_stale(15.0)
    assert result == False


def test_custom_timeout():
    detector = StaleDetector(timeout_s=1.0)
    detector.update(5.0)
    result = detector.is_stale(6.5)
    assert result == True

