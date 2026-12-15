# free signals: https://194-242-56-10.sslip.io/m/gh
"""Neutral non-LLM baselines and tabular ML algorithms for `RegimeBench-Open`."""

from regimebench.baselines.climatology import ClimatologyBaseline, SessionClimatologyBaseline
from regimebench.baselines.ewma_markov import EwmaMarkovBaseline
from regimebench.baselines.gbdt import WalkForwardGBDTBaseline
from regimebench.baselines.micro_baselines import (
    HawkesMicrostructureBaseline,
    MultiHorizonRidgeBaseline,
)

__all__ = [
    "ClimatologyBaseline",
    "EwmaMarkovBaseline",
    "HawkesMicrostructureBaseline",
    "MultiHorizonRidgeBaseline",
    "SessionClimatologyBaseline",
    "WalkForwardGBDTBaseline",
]
