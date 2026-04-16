GOOD_SLEEP_HOURS = 7
MIN_SLEEP_HOURS = 5

GOOD_SCORE = 4
MEDIUM_SCORE = 2


def calculate_sleep_score(hours_sleep, wake_count):
    score = 0

    if hours_sleep >= GOOD_SLEEP_HOURS:
        score += 2
    elif hours_sleep >= MIN_SLEEP_HOURS:
        score += 1

    if wake_count == 0:
        score += 2
    elif wake_count <= 2:
        score += 1

    return score


def get_sleep_quality(score):
    if score >= GOOD_SCORE:
        return "Tidur Baik"
    elif score >= MEDIUM_SCORE:
        return "Tidur Cukup"
    else:
        return "Tidur Buruk"


def main():
    hours_sleep = int(input("Berapa jam tidur: "))
    wake_count = int(input("Berapa kali terbangun: "))

    score = calculate_sleep_score(hours_sleep, wake_count)
    quality = get_sleep_quality(score)

    print("Kualitas tidur:", quality)


main()