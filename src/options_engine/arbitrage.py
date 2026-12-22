import math

from options_engine.contracts import OptionContract, OptionType

def discount_factor(rate: float, time_to_expiry: float) -> float:
    return math.exp(-rate * time_to_expiry)


def price_bounds(
    spot: float,
    rate: float,
    contract: OptionContract,
) -> tuple[float, float]:

    if contract.option_type == OptionType.CALL:
        lower_bound = max(spot - contract.strike * discount_factor(rate, contract.time_to_expiry), 0.0)
        upper_bound = spot
    else:
        lower_bound = max(contract.strike * discount_factor(rate, contract.time_to_expiry) - spot, 0.0)
        upper_bound = contract.strike * discount_factor(rate, contract.time_to_expiry)
    return (lower_bound, upper_bound)   

def implied_put_price(
    call_price: float,
    spot: float,
    strike: float,
    rate: float,
    time_to_expiry: float
) -> float:
    # Use the put-call parity relationship to derive the implied put price
    return call_price - spot + strike * discount_factor(rate, time_to_expiry)

def parity_error(
    call_price: float,
    put_price: float,
    spot: float,
    strike: float,
    rate: float,
    time_to_expiry: float
) -> float:
    # Calculate the theoretical put price using put-call parity
    theoretical_put_price = implied_put_price(call_price, spot, strike, rate, time_to_expiry)
    # Return the difference between the actual put price and the theoretical put price
    return abs(put_price - theoretical_put_price)