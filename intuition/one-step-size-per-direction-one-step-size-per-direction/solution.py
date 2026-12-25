import math

def steps(slopes_seen, step_size):
    next_steps = []

    for slopes in slopes_seen:
        n = len(slopes)
        mean = sum(slopes) / n
        rms = math.sqrt(sum(s**2 for s in slopes) / n)

        step = -step_size * mean / rms if rms != 0 else 0
        next_steps.append(step)

    return next_steps