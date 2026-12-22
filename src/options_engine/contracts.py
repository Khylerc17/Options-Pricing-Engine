from dataclasses import dataclass
from enum import Enum


class OptionType(Enum):
    CALL = "call"
    PUT = "put"


class ExerciseStyle(Enum):
    EUROPEAN = "european"
    AMERICAN = "american"


@dataclass(frozen=True)
class OptionContract:
    premium: float
    strike: float
    time_to_expiry: float
    option_type: OptionType
    exercise_style: ExerciseStyle


@dataclass(frozen=True)
class MarketData:
    spot: float
    volatility: float
    risk_free_rate: float
    dividend_yield: float = 0.0