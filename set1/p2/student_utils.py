# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P2 | 2026-11-22
def compute_average(values):
    total = 0.0
    count = 0
    for value in values:
        total = total + value
        count = count + 1
    return total / count

def maximum_grade(values):
    return max(values)

def minimum_grade(values):
    return min(values)

def check_result(values):
    answer = "FAIL"
    if compute_average(values) >= 75:
        answer = "PASS"
    return answer
