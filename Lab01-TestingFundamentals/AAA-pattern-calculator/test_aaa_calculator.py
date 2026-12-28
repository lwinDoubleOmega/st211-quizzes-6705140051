from calculator import add, divide


def test_add_two_prices():
    # Arrange
    book = 80
    pen = 15

    # Act
    total = add(book, pen)

    # Assert
    assert total == 95


def test_split_bill():
    bill = 240
    people = 3
    each_person = divide(bill, people)
    assert each_person == 80
