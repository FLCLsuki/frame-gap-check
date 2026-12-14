"""Report missing frame ranges without opening image files."""
import argparse
import re
from collections import defaultdict
from pathlib import Path


def gaps(names):
    groups = defaultdict(set)
    for name in names:
        match = re.fullmatch(r"(.*?)([0-9]{1,18})(\.(?:png|jpe?g|exr|tiff?|webp|dpx))", name, re.I)
        if match and not match[1][-1:].isdigit():
            prefix, digits, suffix = match.groups()
            groups[prefix, suffix.lower()].add(int(digits))
    for (prefix, suffix), numbers in sorted(groups.items()):
        ordered = sorted(numbers)
        for left, right in zip(ordered, ordered[1:]):
            if right > left + 1:
                yield prefix + "#" + suffix, left + 1, right - 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=Path.cwd())
    folder = parser.parse_args().folder
    try:
        missing = list(gaps(p.name for p in folder.iterdir() if p.is_file()))
    except OSError as error:
        parser.error(str(error))
    for pattern, start, end in missing:
        print(pattern, start if start == end else f"{start}-{end}")
    return int(bool(missing))


if __name__ == "__main__":
    raise SystemExit(main())
