def test_addition():
    result = 1 + 1
    print("Addition result:", result)
    assert result == 2

def test_string():
    assert "hello".upper() == "HELLO"

def test_list_length():
    fruits = ["apple", "banana", "cherry"]
    assert len(fruits) == 3
