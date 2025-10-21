def main():
    try:
        x = float(input("Adja meg az első számot: ").strip())
        y = float(input("Adja meg a második számot: ").strip())
        z = float(input("Adja meg a harmadik számot: ").strip())
    except ValueError:
        print("Érvénytelen bemenet: számot kell megadni.")
        return

    nums = [x,y,z]
    nums.sort()
    print("Növekvő sorrend:", nums[0], nums[1], nums[2])

if __name__ == "__main__":
    main()