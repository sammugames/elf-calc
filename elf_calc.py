import math

history = []

print("--- ELF CALC CLI ---")
print("north pole calculator + vedic math tricks")

while True:
    print("\nwhat do you want to do?")
    print("1. basic math (+, -, *, /, ^, %)")
    print("2. sci math (sqrt, sin, cos, tan, log, fact)")
    print("3. vedic math tricks (step by step)")
    print("4. toy workshop calculator")
    print("5. gift bag weight check")
    print("6. sleigh fuel and time")
    print("7. naughty or nice checker")
    print("8. check history")
    print("0. exit")

    choice = input("\nenter choice: ").strip()

    if choice == "1":
        try:
            a = float(input("first number: "))
            op = input("operator (+, -, *, /, ^, %): ").strip()
            b = float(input("second number: "))

            if op == "+":
                ans = a + b
            elif op == "-":
                ans = a - b
            elif op == "*":
                ans = a * b
            elif op == "/":
                if b == 0:
                    print("cant divide by 0 bro")
                    continue
                ans = round(a / b, 4)
            elif op == "^":
                ans = a ** b
            elif op == "%":
                ans = a % b
            else:
                print("wrong operator")
                continue

            if ans == int(ans):
                ans = int(ans)

            print("ans =", ans)

            if op == "*":
                if a == 11 or b == 11:
                    n = int(b if a == 11 else a)
                    if 10 <= n <= 99:
                        d1 = n // 10
                        d2 = n % 10
                        print(f"vedic trick: put {d1} and {d2} on sides and {d1}+{d2}={d1+d2} in middle -> {ans}")
                elif a == b and int(a) % 10 == 5 and a == int(a):
                    front = int(a) // 10
                    print(f"vedic trick: {front} x {front+1} = {front*(front+1)}, put 25 at end -> {ans}")
                elif b == 5 or a == 5:
                    other = a if b == 5 else b
                    print(f"vedic trick: half of {other} is {other/2}, move decimal -> {ans}")

            history.append(f"{a} {op} {b} = {ans}")
        except:
            print("type valid numbers please")

    elif choice == "2":
        op = input("type sqrt, sin, cos, tan, log, or fact: ").strip().lower()
        try:
            num = float(input("enter number: "))
            if op == "sqrt":
                if num < 0:
                    print("no negative sqrt")
                    continue
                ans = round(math.sqrt(num), 4)
            elif op == "sin":
                ans = round(math.sin(math.radians(num)), 4)
            elif op == "cos":
                ans = round(math.cos(math.radians(num)), 4)
            elif op == "tan":
                ans = round(math.tan(math.radians(num)), 4)
            elif op == "log":
                if num <= 0:
                    print("number must be > 0")
                    continue
                ans = round(math.log10(num), 4)
            elif op == "fact":
                if num < 0 or num != int(num):
                    print("enter a positive whole number")
                    continue
                ans = math.factorial(int(num))
            else:
                print("wrong option")
                continue

            print("ans =", ans)
            history.append(f"{op}({num}) = {ans}")
        except:
            print("enter a valid number")

    elif choice == "3":
        print("\n--- vedic math tricks ---")
        print("a. multiply any number by 11")
        print("b. square any number ending with 5")
        print("c. multiply two numbers near 100 (nikhilam)")
        print("d. criss-cross 2 digit multiply")
        print("e. square any 2 digit number fast")

        trick = input("choose (a/b/c/d/e): ").strip().lower()

        if trick == "a":
            try:
                n = int(input("enter number (like 43 or 254): "))
                ans = n * 11
                s = str(n)
                print(f"trick: keep {s[0]} and {s[-1]} on ends, add neighbour digits in between")
                print("ans =", ans)
                history.append(f"vedic 11x{n} = {ans}")
            except:
                print("enter a whole number")

        elif trick == "b":
            try:
                n = int(input("enter number ending in 5 (like 35 or 85): "))
                if n % 10 != 5:
                    print("number must end with 5!")
                    continue
                front = n // 10
                part1 = front * (front + 1)
                ans = n * n
                print(f"trick: {front} x ({front}+1) = {part1}, then stick 25 at the end")
                print("ans =", ans)
                history.append(f"vedic {n}^2 = {ans}")
            except:
                print("enter a whole number")

        elif trick == "c":
            try:
                x = int(input("first number near 100 (like 94 or 106): "))
                y = int(input("second number near 100 (like 97 or 104): "))
                d1 = x - 100
                d2 = y - 100
                left = x + d2
                right = d1 * d2
                ans = x * y
                print(f"diff from 100: {d1} and {d2}")
                print(f"left part: {x} + ({d2}) = {left} -> {left * 100}")
                print(f"right part: ({d1}) x ({d2}) = {right}")
                print(f"combine: {left * 100} + ({right}) = {ans}")
                history.append(f"vedic {x}x{y} = {ans}")
            except:
                print("enter whole numbers")

        elif trick == "d":
            try:
                x = int(input("first 2-digit number: "))
                y = int(input("second 2-digit number: "))
                if x < 10 or x > 99 or y < 10 or y > 99:
                    print("2 digit numbers only bro")
                    continue
                a1 = x // 10
                a2 = x % 10
                b1 = y // 10
                b2 = y % 10
                ans = x * y
                print(f"right: {a2}x{b2} = {a2*b2}")
                print(f"cross: ({a1}x{b2}) + ({a2}x{b1}) = {(a1*b2)+(a2*b1)}")
                print(f"left: {a1}x{b1} = {a1*b1}")
                print("ans =", ans)
                history.append(f"vedic {x}x{y} = {ans}")
            except:
                print("enter whole numbers")

        elif trick == "e":
            try:
                n = int(input("enter 2-digit number: "))
                if n < 10 or n > 99:
                    print("2 digit number only")
                    continue
                a = n // 10
                b = n % 10
                ans = n * n
                print(f"trick (a^2 | 2ab | b^2): {a*a} | {2*a*b} | {b*b}")
                print("ans =", ans)
                history.append(f"vedic square {n} = {ans}")
            except:
                print("enter a whole number")
        else:
            print("pick a, b, c, d, or e")

    elif choice == "4":
        try:
            toys = int(input("how many toys to make?: "))
            hrs = float(input("how many hours left?: "))
            if toys <= 0 or hrs <= 0:
                print("enter positive numbers")
                continue
            elves = math.ceil(toys / (4 * hrs))
            canes = elves * math.ceil(hrs) * 2
            dust = toys * 15
            print("elves needed:", elves)
            print("candy canes:", canes)
            print("magic dust (g):", dust)
            history.append(f"workshop: {toys} toys -> {elves} elves")
        except:
            print("invalid numbers")

    elif choice == "5":
        try:
            limit = float(input("max sack weight (kg): "))
            n = int(input("how many gift boxes?: "))
            total = 0
            for i in range(n):
                w = float(input(f"box {i+1} weight (kg): "))
                total += w
            print("total weight:", round(total, 2), "kg")
            if total <= limit:
                print("safe! space left:", round(limit - total, 2), "kg")
            else:
                print("too heavy! over by", round(total - limit, 2), "kg")
            history.append(f"bag: {round(total, 2)}/{limit} kg")
        except:
            print("enter valid numbers")

    elif choice == "6":
        try:
            dist = float(input("distance (km): "))
            wind = float(input("wind speed (km/h): "))
            speed = max(100, 450 - (wind * 1.5))
            hrs = round(dist / speed, 2)
            carrots = math.ceil((dist / 10) * 8)
            print("speed:", round(speed, 1), "km/h")
            print("time:", hrs, "hrs")
            print("carrots needed:", carrots)
            history.append(f"sleigh: {dist}km in {hrs}hrs")
        except:
            print("invalid numbers")

    elif choice == "7":
        name = input("person name: ").strip()
        try:
            good = int(input("good deeds: "))
            bad = int(input("pranks done: "))
            score = (good * 10) - (bad * 8)
            status = "NICE LIST" if score >= 30 else "NAUGHTY LIST"
            print(name, "scored", score, "->", status)
            history.append(f"{name}: {status} ({score})")
        except:
            print("enter whole numbers")

    elif choice == "8":
        print("\n--- past calculations ---")
        if len(history) == 0:
            print("nothing here yet")
        else:
            for item in history:
                print("-", item)

    elif choice == "0":
        print("bye!")
        break

    else:
        print("pick between 0 to 8")
