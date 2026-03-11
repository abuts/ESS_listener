import pytest

from solution import Event, Parameter


def test_read_monitoring():
    events = []

    def hook(event: Event):
        events.append(event)

    p = Parameter(10, 5)
    p.add_hook(hook)

    _ = p.length

    assert len(events) == 1
    e = events[0]

    assert e.operation == "get"
    assert e.attribute == "length"
    assert e.value == 10


def test_write_monitoring():
    events = []

    def hook(event: Event):
        events.append(event)

    p = Parameter(10, 5)
    p.add_hook(hook)

    p.length = 20

    assert len(events) == 1
    e = events[0]

    assert e.operation == "set"
    assert e.attribute == "length"
    assert e.old_value == 10
    assert e.new_value == 20


def test_multiple_hooks():
    log1 = []
    log2 = []

    def hook1(event):
        log1.append(event)

    def hook2(event):
        log2.append(event)

    p = Parameter(1, 2)
    p.add_hook(hook1)
    p.add_hook(hook2)

    _ = p.width

    assert len(log1) == 1
    assert len(log2) == 1


def test_hook_error_behavior():
    called = []

    def bad_hook(event):
        raise RuntimeError("failure")

    def good_hook(event):
        called.append(event)

    p = Parameter(1, 2)
    p.add_hook(bad_hook)
    p.add_hook(good_hook)

    with pytest.raises(RuntimeError):
        _ = p.length

    assert len(called) == 1