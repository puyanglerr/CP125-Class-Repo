def find_overdraft_days(balance, transactions):
    result = []
    current = balance

    for i in range(len(transactions)):
        current += transactions[i]
        if current < 0:
            result.append(i)

    return result

#exercise 7
def get_dry_spells(readings):
    result = []
    current = 0

    for item in readings:
        if item == 0:
            current += 1
        else:
            if current > 0:
                result.append(current)
                current = 0
    if current > 0:
        result.append(current)

    return result

def find_longest_dry_spell(readings):
    spells = get_dry_spells(readings)
    if len(spells) == 0:
        return 0
    return max(spells)

#exercise 8
def find_personal_bests(times):
    result = []
    best = None

    for i in range(len(times)):
        if best is None or times[i] < best:
            result.append(i)
            best = times[i]

    return result