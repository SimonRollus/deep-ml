def pairwise_cosine_similarity(X):

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    def norm(v):
        return dot(v, v) ** 0.5

    def normalize(v):
        magnitude = norm(v)
        return [x / magnitude if magnitude else 0.0 for x in v]

    normalized = list(map(normalize, X))

    return [
        [round(dot(a, b), 4) for b in normalized]
        for a in normalized
    ]