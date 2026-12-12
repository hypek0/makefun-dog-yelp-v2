"""Writes the one-line dog Yelp review to entry.txt in the output directory."""

import os

LINE = "★★★★☆ He has rehearsed my funeral 40 times: googling 'how long do dogs live' at 3 a.m., crying, then steak for breakfast. I am four. I sleep on his feet so he can feel I'm still here."


def main():
    os.umask(0o022)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = out + "/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
