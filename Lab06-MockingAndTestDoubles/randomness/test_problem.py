from random_weather import describe_weather


def test_random_weather_is_a_known_description():
    # A single run only checks whichever temperature came up.
    assert describe_weather() in ["Freezing", "Cold", "Warm", "Hot"]
