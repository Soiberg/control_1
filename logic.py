def calculate_mood(energy, stress, sleep, anxiety, positive):
    score = energy + sleep + positive - stress - anxiety

    if score >= 12:
        return "Радость"
    if energy <= 3 and sleep <= 3:
        return "Усталость"
    if stress >= 7 and anxiety >= 7:
        return "Тревога"
    if score <= 4:
        return "Грусть"
    return "Спокойствие"


def mood_image(mood):
    return {
        "Радость": "assets/joy.png",
        "Спокойствие": "assets/calm.png",
        "Грусть": "assets/sad.png",
        "Усталость": "assets/tired.png",
        "Тревога": "assets/anxiety.png"
    }.get(mood, "")
