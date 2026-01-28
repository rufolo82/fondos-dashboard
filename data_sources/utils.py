def is_morningstar_id(code):
    return code.startswith("0P")

def fund_score(row):
    score = 0
    try:
        score += float(row["⭐ Morningstar"]) * 6
    except:
        pass
    try:
        r3y = float(str(row["3Y (%)"]).replace("%", ""))
        score += r3y * 2
    except:
        pass
    try:
        ter = float(str(row["TER"]).replace("%", ""))
        score += max(0, 20 - ter * 10)
    except:
        pass
    return round(score, 1)
