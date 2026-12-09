from math import exp
from random import Random
from decay import Observation, estimate


def fixture(mode):
    if mode not in ("decay","stuck","reentry"):
        raise ValueError("Choose a synthetic sensor trace.")
    rng = Random(73)
    rows = []
    for minute in range(0,56,5):
        value = 420+900*exp(-2.1*minute/60)+rng.uniform(-7,7)
        if mode=="stuck":
            value=985.0
        elif mode=="reentry" and minute>=35:
            value+=(minute-30)*24
        rows.append(Observation(minute,round(value,1)))
    return rows


def run(inputs):
    train = int(inputs.get("train","7"))
    settings = estimate(fixture(inputs.get("mode")),420,train)
    out = [[minute,measured,None if expected is None else round(expected,1),
            None if expected is None else round(measured-expected,1), "Fit" if index<train else "Evaluation"]
           for index,(minute,measured,expected) in enumerate(settings["points"])]
    metrics = [["Model",settings["status"]]]
    if settings["airChanges"] is not None:
        metrics.extend([["Estimated exchange",f"{settings['airChanges']:.2f}/h"],
                        ["Held-out RMSE",f"{settings['rmse']:.1f} ppm"],
                        ["Constant baseline RMSE",f"{settings['baselineRmse']:.1f} ppm"]])
    marks = [{"label":f"{row[0]} min","value":row[1],
              "detail":f"{row[0]} min · {row[1]} ppm measured · {row[2] if row[2] is not None else 'no estimate'}"}
             for row in out]
    return {
        "summary":"The fitted model uses only the early readings. The evaluation rows remain held out.",
        "metrics":metrics,
        "chart":{"title":"Observed concentration across the trace (ppm)","points":marks},
        "table":{"title":"Observed and fitted readings","columns":["Minute","Observed ppm","Modeled ppm","Residual ppm","Use"],"rows":out},
    }
