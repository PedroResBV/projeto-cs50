from project import parse_height
from project import parse_weight
from project import parse_birthday
from project import parse_tournaments_played
from project import parse_wins
from project import parse_prize
from project import calculate_age
from datetime import date
import pytest




def test_parse_height():
    assert parse_height("1.90m") == 1.90
    with pytest.raises(ValueError):
        parse_height("aa1")
    with pytest.raises(ValueError):
        parse_height("0.49m")
    with pytest.raises(ValueError):
        parse_height("")

def test_parse_weight():
    assert parse_weight("90kg") == 90.0
    with pytest.raises(ValueError):
        parse_weight("aa213a")
    with pytest.raises(ValueError):
        parse_weight("19kg")
    with pytest.raises(ValueError):
        parse_weight("")



def test_parse_birthday():
    assert parse_birthday("1996-08-29") == date.fromisoformat("1996-08-29")
    with pytest.raises(ValueError):
        parse_birthday("1997/08/18")
    with pytest.raises(ValueError):
        parse_birthday("2027-08-18")
    with pytest.raises(ValueError):
        parse_birthday("2020-08-18")
    with pytest.raises(ValueError):
        parse_birthday("")






def test_parse_tournaments_played():
    assert parse_tournaments_played("60") == 60
    with pytest.raises(ValueError):
        parse_tournaments_played("aa213a")
    with pytest.raises(ValueError):
        parse_tournaments_played("-19")
    with pytest.raises(ValueError):
        parse_tournaments_played("")




def test_parse_wins():
    assert parse_wins("19", 60) == 19
    with pytest.raises(ValueError):
        parse_wins("aa213a",60)
    with pytest.raises(ValueError):
        parse_wins("-19",60)
    with pytest.raises(ValueError):
        parse_wins("61",60)
    with pytest.raises(ValueError):
        parse_wins("",60)


def test_parse_prize():
    assert parse_prize("100000") == 100000.00
    assert parse_prize("$100000") == 100000.00
    assert parse_prize("100,000") == 100000.00
    assert parse_prize("1000.00") == 1000.00
    with pytest.raises(ValueError):
        parse_prize("10.0.0")
    with pytest.raises(ValueError):
        parse_prize("10.000")
    with pytest.raises(ValueError):
        parse_prize("aa213a")
    with pytest.raises(ValueError):
        parse_prize("10.")
    with pytest.raises(ValueError):
        parse_prize("10.aa")
    with pytest.raises(ValueError):
        parse_prize("-10")



def test_calculate_age():
    assert calculate_age(date.today()) == 0
