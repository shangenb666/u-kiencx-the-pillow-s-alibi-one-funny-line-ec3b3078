"""The Pillow's Alibi: One Funny Line entry.

Courtroom alibi built on the whispered five-more-minutes at 6:58.
"""

ENTRY = "Your Honor, I cradled his head through 3 snoozes; at 6:58 he whispered 'five more minutes,' so I counted 47, kept the cool side ready, and accepted the blame."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
