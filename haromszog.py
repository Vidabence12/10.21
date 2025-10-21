def main():
    try:
        a = float(input("Adja meg az a oldalt: ").strip())
        b = float(input("Adja meg a b oldalt: ").strip())
        c = float(input("Adja meg az c oldalt: ").strip())
    except ValueError:
        print("Érvénytelen bemenet: számot kell megadni.")
        return

    if a <= 0 or b <= 0 or c <= 0:
        print("Az oldalaknak pozitív számoknak kell lenniük.")
        return

    if a + b > c and a + c > b and b + c > a:
        print("Ebből a három oldalból szerkeszthető háromszög.")
    else:
        print("Ebből a három oldalból NEM szerkeszthető háromszög.")

if __name__ == "__main__":
    main()