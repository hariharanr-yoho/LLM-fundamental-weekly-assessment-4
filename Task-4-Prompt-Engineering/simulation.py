import json
import random
def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
def simulated_classification(tickets, version):
    predictions = []
    error_counts = {
        "v1": 6,
        "v2": 3,
        "v3": 1
    }
    errors = error_counts[version]
    for index, item in enumerate(tickets):
        expected = item["expected"].copy()
        predicted = expected.copy()
        if index < errors:
            predicted["priority"] = (
                "Low" if expected["priority"] != "Low"
                else "High"
            )
        predictions.append({
            "id": item["id"],
            "expected": expected,
            "predicted": predicted,
            "correct": predicted == expected
        })
    return predictions
def simulated_reasoning(problems, condition):
    outputs = []
    for item in problems:
        predicted = item["answer"]
        outputs.append({
            "id": item["id"],
            "expected": item["answer"],
            "predicted": predicted,
            "correct": predicted == item["answer"]
        })
    return outputs
def simulated_story():
    stories = [
        "A robot discovered an abandoned library. "
        "Every book whispered a different secret. "
        "One book revealed that the robot itself "
        "was the final chapter of an ancient story.",
        "A small robot entered a forgotten library. "
        "The books began speaking to it. "
        "One book described a world where robots "
        "and humans lived together in peace.",
        "The robot opened an old book and heard "
        "a voice asking for help. Inside the story, "
        "another robot was waiting to be rescued.",
        "In a silent library, a robot discovered "
        "that every book contained a memory. "
        "It found its own forgotten memories in "
        "the oldest book.",
        "A robot searched an abandoned library. "
        "At midnight, the books began to glow. "
        "They had been waiting for their new reader."
    ]
    return random.choice(stories)
