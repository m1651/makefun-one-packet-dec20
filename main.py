import os

SENTENCE = (
    "Temper an egg yolk and spoonful of Kewpie mayo with hot broth off "
    "the heat, then whisk it back for a silky, golden, tonkotsu-rich "
    "soup that glossily clings to each springy noodle."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
