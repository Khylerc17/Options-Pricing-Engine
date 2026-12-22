import pytest

from options_engine.contracts import ExerciseStyle, OptionContract, OptionType
from options_engine.payoffs import payoff, profit

    
@pytest.mark.parametrize(
    "spot, strike, expected",
    [
        (120, 100, 20),
        (80, 100, 0),
        (100, 100, 0),
    ]
)
def test_call_payoff(spot, strike, expected):
    contract = OptionContract(premium=0.0, option_type=OptionType.CALL, strike=strike, time_to_expiry=1.0, exercise_style=ExerciseStyle.EUROPEAN)
    assert payoff(contract, spot) == expected


@pytest.mark.parametrize(
    "spot, strike, expected",
    [
        (80, 100, 20),
        (120, 100, 0),
        (100, 100, 0),
    ]
)
def test_put_payoff(spot, strike, expected):
    contract = OptionContract(premium=0.0, option_type=OptionType.PUT, strike=strike, time_to_expiry=1.0, exercise_style=ExerciseStyle.EUROPEAN)
    assert payoff(contract, spot) == expected


@pytest.mark.parametrize(
    "spot, strike, expected",
    [
        (120, 100, 15),
        (80, 100, -5),
        (100, 100, -5),
    ]
)
def test_profit(spot, strike, expected):
    contract = OptionContract(premium=5.0, option_type=OptionType.CALL, strike=strike, time_to_expiry=1.0, exercise_style=ExerciseStyle.EUROPEAN)
    assert profit(contract, spot) == expected