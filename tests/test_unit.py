from app import make_greeting

def test_make_greeting_basic():
    assert make_greeting("Alice") == "Hello, Alice!"
