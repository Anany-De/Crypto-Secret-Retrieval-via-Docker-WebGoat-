from lab import DUMMY, decode_demo, weak_hash_demo, encryption_demo

def test_decode():
    assert decode_demo()[1] == DUMMY

def test_weak_hash():
    assert weak_hash_demo() == 'lab123'

def test_encryption():
    token, restored = encryption_demo()
    assert restored == DUMMY
    assert DUMMY not in token
