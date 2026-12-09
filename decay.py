"""Calibrate a synthetic room decay trace and score against held-out samples."""
from dataclasses import dataclass
from math import exp, isfinite, log, sqrt
from statistics import fmean


@dataclass(frozen=True)
class Observation:
    minute: int
    ppm: float


def estimate(observations, outdoor, train):
    observations = tuple(observations)
    if (type(train) is not int or not 4<=train<=len(observations)-3 or len(observations)>500 or
        not isfinite(outdoor) or not 250<=outdoor<=900):
        raise ValueError("Use at least four training and three evaluation readings and a bounded reference.")
    elapsed = [item.minute-observations[0].minute for item in observations]
    measured = [item.ppm for item in observations]
    if (any(type(row.minute) is not int for row in observations) or elapsed[-1]>1440 or
        any(right<=left for left,right in zip(elapsed,elapsed[1:])) or
        any(not isfinite(value) or not outdoor+8<=value<=10000 for value in measured)):
        raise ValueError("Readings must be increasing in time and above the outdoor reference by eight ppm.")
    time = elapsed[:train]
    logs = [log(value-outdoor) for value in measured[:train]]
    x, y = fmean(time), fmean(logs)
    slope = sum((a-x)*(b-y) for a,b in zip(time,logs,strict=True)) / sum((a-x)**2 for a in time)
    intercept = y-slope*x
    if slope>=-1e-10:
        return {"status":"No measurable decay","airChanges":None,"rmse":None,"baselineRmse":None,
                "points":[(row.minute,row.ppm,None) for row in observations]}
    predictions = [outdoor+exp(intercept+slope*minute) for minute in elapsed]
    actual = measured[train:]
    baseline = fmean(measured[:train])

    def rmse(candidate):
        return sqrt(fmean((a-b)**2 for a,b in zip(actual,candidate,strict=True)))

    return {"status":"Decay estimated","airChanges":-60*slope,"rmse":rmse(predictions[train:]),
            "baselineRmse":rmse([baseline]*len(actual)),
            "points":[(row.minute,row.ppm,value) for row,value in zip(observations,predictions,strict=True)]}
