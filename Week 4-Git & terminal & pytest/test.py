# 1.
def test_add():
    assert 2 + 3 == 5


# 2.
def test_subtract():
    assert 10 - 4 == 6


# 3.
def test_multiply():
    assert 3 * 4 == 12


# 4.
def test_divide():
    assert 10 / 2 == 5


# 5.
def test_uppercase():
    assert "hello".upper() == "HELLO"


# 6.
def test_list_length():
    assert len([1, 2, 3]) == 3


# 7.
def test_item_exists():
    assert "Python" in ["Python", "Java", "C++"]


# 8.
def test_dictionary():
    user = {"name": "Ali", "age": 20}
    assert user["name"] == "Ali"


# 9.
def test_is_active():
    active = True
    assert active is True


# 10.
def test_even_number():
    def is_even(number):
        return number % 2 == 0

    assert is_even(4) is True