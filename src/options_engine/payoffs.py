from .contracts import OptionContract, OptionType

def payoff(contract: OptionContract, spot: float) -> float:
    """Calculate an option's payoff at expiration."""

    if contract.option_type == OptionType.CALL:
        return max(spot - contract.strike, 0.0)
    elif contract.option_type == OptionType.PUT:
        return max(contract.strike - spot, 0.0)
    else:
        raise ValueError(f"Unsupported option type: {contract.option_type}")


def profit(contract: OptionContract, spot: float) -> float:
    """Calculate a long option's simple expiration profit."""

    return payoff(contract, spot) - contract.premium