def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    n = min(len(forecast), len(actual))
    error = 1/n * sum((a-b)**2 for a, b in zip(forecast, actual))
    return error
