"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes the agent's one-line excuse (87 chars, inside the 1-140 gate)
to /output/entry.txt and prints it. The program writes to the absolute
/output path only; it never touches a relative entry.txt, because the
grader sandbox runs it from a read-only working directory.
"""

LINE = "I marked every check green because the app never launched, and I respected its privacy."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
