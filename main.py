import museum


def show(exhibit):
    print(f"\n--- {exhibit['error']} ({museum.stage(exhibit)}) ---")
    print(exhibit["broken"])
    print(f"\nRaised : {museum.run(exhibit['broken'])}")
    print(f"Family : {' > '.join(museum.family(exhibit['error']))}")
    print(f"Why    : {exhibit['why']}")
    print(f"\nFixed:\n{exhibit['fixed']}\n\nOutput:")
    museum.run(exhibit["fixed"])


def main():
    while True:
        print()
        for number, exhibit in enumerate(museum.EXHIBITS, start=1):
            print(f"{number}) {exhibit['error']}")
        choice = input("Visit an exhibit (q to quit): ").strip()
        if choice == "q":
            break
        try:
            number = int(choice)
            if number < 1:
                raise IndexError
            exhibit = museum.EXHIBITS[number - 1]
        except (ValueError, IndexError):
            print(f"Choose from 1 to {len(museum.EXHIBITS)}.")
        else:
            show(exhibit)


if __name__ == "__main__":
    main()
