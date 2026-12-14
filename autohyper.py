def hype(name, problem, era):
    return f"""Introducing {name}.
I've completely solved {problem}.
A new era—the {era} era—is coming.
I will open-source it."""


if __name__ == "__main__":
    import sys
    print(hype(*sys.argv[1:]))
