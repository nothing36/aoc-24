puz_input = """7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9"""

reports = puz_input.splitlines()
reports_fmt = [[int(x) for x in report.split(" ")] for report in reports]
safe = 0

def is_safe(report):
    '''When given a report, returns True if it is safe, False if not.'''
    trend = None
    for i in range(len(report) - 1):
        diff = report[i + 1] - report[i]
        if not (1 <= abs(diff) <= 3):  # ensure <3 diff and not equal
            return False

        # get trend and update
        cur_trend = 1 if diff > 0 else 2
        if trend is None:
            trend = cur_trend

        # unsafe if trend flips
        elif trend != cur_trend:
            return False
    
    return True

for report in reports_fmt:
    trend = None # 1 asc, 2 desc
    if is_safe(report):
        safe += 1

print(safe)