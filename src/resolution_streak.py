# January 1, 2026

STEP_MIN = 10000
SCREEN_TIME_MAX = 120
PAGES_MIN = 5

def resolution_streak(days):

    for index, day in enumerate(days):
        if not _on_resolution(day):
            return f"Resolution failed on day {index+1}: {index} day streak."

    return f"Resolution on track: {len(days)} day streak."

def _on_resolution(day):

    steps, screen_time, pages = day

    if steps < STEP_MIN:
        print("Not enough steps!")
        return False
    elif screen_time > SCREEN_TIME_MAX:
        print("Too much screen time!")
        return False
    elif pages < PAGES_MIN:
        print("Too many pages!")
        return False
    else:
        return True

