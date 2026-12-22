from decision import classify_observation

MIN_MARGIN = 0.05


def assess_confidence(rankings):

    if not rankings:
        return None, None, None, "unknown"

    name, best_score = rankings[0]

    status = classify_observation(best_score)

    margin = None

    if len(rankings) >= 2:
        second_score = rankings[1][1]
        margin = best_score - second_score

    if status != "unknown":

        if margin is None or margin < MIN_MARGIN:
            status = "ambiguous"

    return name, best_score, margin, status


if __name__ == "__main__":

    tests = [
        [("bedroom", 0.92), ("kitchen", 0.89)],
        [("bedroom", 0.92), ("kitchen", 0.71)],
        [("bedroom", 0.72), ("kitchen", 0.65)],
        [("bedroom", 0.99), ("kitchen", 0.75)],
        [("bedroom", 0.92)],
        []
    ]

    for rankings in tests:
        print(assess_confidence(rankings))