def main():
    try:
        n = int(input("Adjon meg egy egész számot: ").strip())
    except ValueError:
        print("Érvénytelen bemenet: egész számot kell megadni.")
        return

    div3=(n%3==0)
    div5=(n%5==0)

    if div3 and div5:
        print("A szám osztható 3-mal és 5-tel (mindkettővel).")
    elif div3:
        print("A szám osztható 3-mal.")
    elif div5:
        print("A szám osztható 5-tel.")
    else:
        print("A szám nem osztható sem 3-mal, sem 5-tel.")

if __name__ == "__main__":
    main()