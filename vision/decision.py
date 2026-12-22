RECOGNITION_THRESHOLD = 0.85
DUPLICATE_THRESHOLD = 0.97

def classify_observation(score):

    if score >= DUPLICATE_THRESHOLD:
        return "duplicate"
    
    elif score >= RECOGNITION_THRESHOLD:
        return "recognized"
    
    else:
        return "unknown"

#TEST

if __name__ == "__main__":

    scores = [0.32, 0.72, 0.85, 0.91, 0.97, 0.99]

    for score in scores:
        result = classify_observation(score)

        print(score, "->", result)