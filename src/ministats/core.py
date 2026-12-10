def mean(values: list[float]) -> float:
    if not values:
       raise ValueError("mean() of an empty list")
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    if not values:
        raise ValueError("median() of an empty list")
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


#def moving_average(values: list[float], window: int) -> list[float]:
#    if not 1 <= window <= len(values):
#        raise ValueError("window must be between 1 and len(values)")
#    return [mean(values[i : i + window]) for i in range(len(values) - window + 1)]

def moving_average(values: list[float], window: int) -> list[float]:
    if not 1 <= window <= len(values):
        raise ValueError("window must be between 1 and len(values)")
    total = sum(values[:window])
    result = [total / window]
    for i in range(window, len(values)):
        total += values[i] - values[i - window]
        result.append(total / window)
    return result

def variance(values: list[float]) -> float:
    if not values:
        raise ValueError("variance() of an empty list")
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / (len(values) - 1)
