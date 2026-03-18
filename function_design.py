


def analyze_password(password,min_length=8,require_digit=True):
    counter = 0
    missing_rules = []
    if len(password) < min_length:
        missing_rules.append('min_length')
        return ("Heslo prilis kratke"), missing_rules
    else:
        counter += 1
    if require_digit:
        for char in password:
            if char.isdigit():
                counter += 1
                break
            if not char.isdigit():
                continue
            else:
                missing_rules.append("req_digit")
    if counter == 2:
        is_strong = True
    else:
        is_strong = False
    if counter == 2:
        score_percent = 100
    elif counter == 1:
        score_percent = 50
    else:
        score_percent = 0
    return is_strong, score_percent, missing_rules


test1 = analyze_password("ahojakosamas123")
test2 = analyze_password("ahojakosamas123",require_digit=False)
test3 = analyze_password("aho",)
test4 = analyze_password("ahojakosamas")

print(test1)
print(test2)
print(test3)
print(test4)