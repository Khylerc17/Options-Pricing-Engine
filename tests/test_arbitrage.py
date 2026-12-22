import pytest

from options_engine.arbitrage import parity_error, price_bounds
from options_engine.contracts import ExerciseStyle, OptionContract, OptionType
# max(S0 - Ke^-rt, 0) <= C <= S0
# max(Ke^-rt - S0, 0) <= P <= Ke^-rt
    
@pytest.mark.parametrize(
    "spot, strike, rate, expected",
    [
        (120, 100, 0.05, (24.87705755, 120)),
        (80, 100, 0.05, (0, 80)),
        (100, 100, 0.05, (4.87705755, 100)),
    ]
)
def test_call_price_bounds(spot, strike, rate, expected):
    contract = OptionContract(premium=0.0, option_type=OptionType.CALL, strike=strike, time_to_expiry=1.0, exercise_style=ExerciseStyle.EUROPEAN)
    lower_bound, upper_bound = price_bounds(spot, rate, contract)
    assert lower_bound == pytest.approx(expected[0], abs=1e-6, rel=0)
    assert upper_bound == pytest.approx(expected[1], abs=1e-6, rel=0)


@pytest.mark.parametrize(
    "spot, strike, rate, expected",
    [
        (100, 120, 0.05, (14.1475309, 114.1475309)),
        (100, 80, 0.05, (0, 76.09835396)),
        (100, 100, 0.05, (0, 95.12294245)),
    ]
)
def test_put_price_bounds(spot, strike, rate, expected):
    contract = OptionContract(premium=0.0, option_type=OptionType.PUT, strike=strike, time_to_expiry=1.0, exercise_style=ExerciseStyle.EUROPEAN)
    lower_bound, upper_bound = price_bounds(spot, rate, contract)
    assert lower_bound == pytest.approx(expected[0], abs=1e-6, rel=0)
    assert upper_bound == pytest.approx(expected[1], abs=1e-6, rel=0)


@pytest.mark.parametrize(
    "call_price, put_price, spot, rate, expected",
    [
        (100, 100, 100, 0.05, 4.87705755),
        (100, 95.12294245, 100, 0.05, 0),
        (100, 120, 100, 0.05, 24.87705755),
    ]
)
def test_parity_error(call_price, put_price, spot, rate, expected):
    contract = OptionContract(premium=0.0, option_type=OptionType.PUT, strike=100, time_to_expiry=1.0, exercise_style=ExerciseStyle.EUROPEAN)
    parity = parity_error(call_price, put_price, spot, contract.strike, rate, contract.time_to_expiry)
    assert parity == pytest.approx(expected, abs=1e-6, rel=0)
    
    