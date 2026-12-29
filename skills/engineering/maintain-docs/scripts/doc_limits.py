#!/usr/bin/env python3
"""Check Markdown word counts against the merge base or a chosen revision.

Run in the repository. Without --settings the bundled limits give advice only.
Use repository-relative file names. In free and together, a name without
a Markdown extension matches a prefix. A grant buys words only when it rises.
Exit 1 for a broken rule, 2 if the comparison could not run. --removed lists
missing sentences and skips limits, but still returns errors.
"""

import argparse
from collections import Counter
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def git(*args, data=None):
    result = subprocess.run(["git", *args], input=data, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace").strip() or
                         f"Git could not run {args[0]}.")
    return result.stdout


def revision(name):
    try:
        return git("rev-parse", "--verify", "--end-of-options",
                   f"{name}^{{commit}}").decode().strip()
    except ValueError:
        raise ValueError(f"Cannot find commit {name!r}. Choose a local commit.") from None


def comparison_base(base, main, head):
    if base is not None:
        return revision(base)
    try:
        return git("merge-base", head or "HEAD", revision(main)).decode().strip()
    except ValueError:
        raise ValueError(f"No usable merge base with {main!r}. "
                         "Supply a commit with --base or check the main setting.") from None


def markdown(path):
    return path.lower().endswith((".md", ".markdown"))


def decode(path, data):
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError(f"Cannot read {path}. Save it as UTF-8.") from None


def check_links(root, files, links, directories=None):
    """Walk one snapshot component by component. Normalizing '..' first can
    hide a missing folder or cross a link to a different directory."""
    def resolves(alias):
        folder = root
        pending = list(reversed(Path(alias).parts))
        seen = set()
        while pending:
            part = pending.pop()
            if part == "..":
                if folder == root:
                    return False
                folder = folder.parent
                continue
            entry = folder / part
            name = entry.relative_to(root).as_posix()
            target = links.get(name)
            if directories is None and target is None and entry.is_symlink():
                target = os.readlink(entry)
            if target is not None:
                if name in seen or (not pending and os.path.basename(target) in ("", ".", "..")):
                    return False
                seen.add(name)
                path = Path(target)
                if path.is_absolute():
                    if root != path and root not in path.parents:
                        return False
                    folder = root
                    path = path.relative_to(root)
                pending.extend(reversed(path.parts))
            elif not pending:
                return name in files
            else:
                if directories is None:
                    if not entry.is_dir():
                        return False
                elif entry not in directories:
                    return False
                folder = entry
        return False

    for alias in links:
        if markdown(alias) and not resolves(alias):
            raise ValueError(f"Make {alias} point to a Markdown document in the repository.")


def snapshot(root, rev, settings_path, *, base=False):
    """Read the documents and any settings from one tree, by blob ID so even
    paths containing newlines work. A missing blob must never count as empty."""
    blobs, aliases, directories = {}, set(), set()
    for row in git("ls-tree", "-rtz", "--full-tree", rev).split(b"\0"):
        if not row:
            continue
        info, name = row.split(b"\t", 1)
        path = os.fsdecode(name)
        mode, kind, oid = info.split()
        if kind == b"tree":
            directories.add(root / path)
            continue
        if path == settings_path or markdown(path) or (not base and mode == b"120000"):
            if kind != b"blob" or (mode == b"120000" and path == settings_path):
                raise ValueError(f"Expected a regular file at {path} in {rev}.")
            if mode == b"120000":
                aliases.add(path)
            blobs[path] = oid
    data = b"".join(oid + b"\n" for oid in blobs.values())
    stream = io.BytesIO(git("cat-file", "--batch", data=data))
    files = {}
    for path, oid in blobs.items():
        header = stream.readline().split()
        if header[:2] != [oid, b"blob"]:
            raise ValueError(f"Cannot read {path} in {rev}. Check the Git objects.")
        files[path] = stream.read(int(header[2]))
        if stream.read(1) != b"\n":
            raise ValueError(f"Incomplete copy of {path} in {rev}.")
    settings = files.pop(settings_path, None)
    links = {path: os.fsdecode(files.pop(path)) for path in sorted(aliases)}
    if not base:
        check_links(root, files, links, directories)
    return files, settings


def working_documents(root):
    """The index supplies names only. A deletion on disk removes the file."""
    names = git("ls-files", "-z", "--full-name", "--cached", "--others",
                "--exclude-standard", "--", ":/")
    files, links = {}, {}
    for name in names.split(b"\0"):
        path = os.fsdecode(name)
        if not markdown(path):
            continue
        file = root / path
        if not file.parent.resolve().is_relative_to(root):
            raise ValueError(f"Expected a regular file inside the repository at {path}.")
        if file.is_symlink():
            links[path] = os.readlink(file)
            continue
        try:
            files[path] = file.read_bytes()
        except (FileNotFoundError, IsADirectoryError):
            continue
    check_links(root, files, links)
    return files


def matches(path, pattern):
    return path == pattern if markdown(pattern) else path.startswith(pattern)


def free(settings, path):
    return any(matches(path, pattern) for pattern in settings["free"])


def decode_documents(files, settings=None):
    """Old or exempt text can still count without blocking a repair."""
    return {path: (data.decode("utf-8", errors="replace")
                   if settings is None or free(settings, path) else decode(path, data))
            for path, data in files.items()}


def number(value):
    return type(value) is int and value >= 0


def label(value):
    return isinstance(value, str) and bool(value.strip())


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Remove the duplicate setting {key!r}.")
        result[key] = value
    return result


def read_settings(text, source):
    try:
        value = json.loads(text, object_pairs_hook=unique_keys)
    except ValueError as error:
        raise ValueError(f"Check {source}. {error}") from None
    if not isinstance(value, dict):
        raise ValueError(f"Use a JSON object in {source}.")
    return value


def validate(settings, files):
    checks = {"documents": number, "entries": number, "only_warn": label, "free": label}
    unknown = settings.keys() - checks.keys() - {"main", "default", "advice", "together"}
    if unknown:
        raise ValueError(f"Remove unknown settings {', '.join(sorted(unknown))}.")
    if not label(settings.get("main")) or not number(settings.get("default")):
        raise ValueError("Set main to a branch and default to a whole number of words.")
    if not isinstance(settings.get("advice", ""), str):
        raise ValueError("Use text for advice.")
    for key, check in checks.items():
        values = settings.setdefault(key, {})
        if not isinstance(values, dict):
            raise ValueError(f"Use a map of names to values for {key}.")
        for path, value in values.items():
            if not label(path) or not check(value):
                expected = "a word count" if check is number else "a reason"
                raise ValueError(f"Give {key} a document name and {expected} for {path!r}.")
            if files is not None and path not in files and not (
                    key == "free" and any(matches(p, path) for p in files)):
                raise ValueError(f"No document matches {path!r}. Correct it in {key}.")
    groups = settings.setdefault("together", [])
    if not isinstance(groups, list):
        raise ValueError("Use a list of groups for together.")
    names = set()
    for group in groups:
        if not isinstance(group, dict) or group.keys() != {"name", "paths", "granted"}:
            raise ValueError("Each together group takes only name, paths and granted.")
        name, paths = group["name"], group["paths"]
        if not label(name) or name in names or not number(group["granted"]):
            raise ValueError(f"Give group {name!r} a unique name and a whole number for granted.")
        names.add(name)
        if not isinstance(paths, list) or not paths:
            raise ValueError(f"List the paths for {name}.")
        for path in paths:
            if not label(path) or (files is not None and not any(matches(p, path) for p in files)):
                raise ValueError(f"No document matches {path!r}. Correct it in {name}.")


def pair_changes(removed, added, *, documents=False):
    """Pair the most shared words first, without spending an old count twice.
    For renames (including untracked moves), require at least half of the
    longer file, for entries more than half the shorter one's words. An entry
    paired so still has to be the same one, see `reworded`."""
    pairs = []
    for new, right in added.items():
        size = sum(right.values())
        for old, left in removed.items():
            shared = sum((left & right).values())
            shortest, longest = sorted((sum(left.values()), size))
            enough = 2 * shared >= longest if documents else 2 * shared > shortest
            if enough:
                pairs.append((-shared, longest, new, old))
    matched, used = {}, set()
    for _, _, new, old in sorted(pairs):
        if new not in matched and old not in used:
            matched[new] = old
            used.add(old)
    return matched


def renames(before, after):
    lost = {p: Counter(before[p].split()) for p in before.keys() - after.keys()}
    new = {p: Counter(after[p].split()) for p in after.keys() - before.keys()}
    return pair_changes(lost, new, documents=True)


ITEM = re.compile(r"^(?:[-*+]|\d+[.)])(?:[ \t]+|$)")
HEADING = re.compile(r"^ {0,3}#{1,6}(?:[ \t]+|$)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def prose_lines(text):
    """Leave blank lines for fenced examples so locations stay accurate."""
    fence = None
    for line in text.splitlines():
        mark = FENCE.match(line)
        if fence:
            if mark and mark[1].startswith(fence) and not mark[2].strip():
                fence = None
            yield ""
        elif mark and not (mark[1][0] == "`" and "`" in mark[2]):
            fence = mark[1]
            yield ""
        else:
            yield line


def entries(text):
    """Yield line numbers and words, keeping nested items in their parent."""
    current = []
    blank = False
    for line, part in enumerate(prose_lines(text), 1):
        if not part.strip():
            blank = True
            continue
        starts = ITEM.match(part)
        if current and (starts or HEADING.match(part) or (blank and not part[0].isspace())):
            yield start, tuple(current)
            current = []
        blank = False
        if starts:
            start = line
        if starts or current:
            current.extend(part.split())
    if current:
        yield start, tuple(current)


def reworded(was, now):
    """Whether an entry is still the same one, for two that share most words.
    Unrelated ones often do too, but seldom in the same order. So it keeps its
    first eleven words, as a title, or a third of the shorter one's pairs of
    words beside each other, or it only lost words or only gained some."""
    shorter, longer = sorted((was, now), key=len)
    left = iter(longer)
    if was[:11] == now[:11] or all(word in left for word in shorter):
        return True
    old_pairs, new_pairs = (Counter(zip(words, words[1:])) for words in (was, now))
    return 3 * sum((old_pairs & new_pairs).values()) >= len(shorter) - 1


def entry_problems(before, after, old_paths, limits):
    # Reserve exact matches first, including moves and duplicate entries.
    old = {(path, line): words for path in sorted(old_paths)
           for line, words in entries(before.get(path, ""))}
    remaining = {}
    for place, words in old.items():
        remaining.setdefault(words, []).append(place)
    changed = {}
    for path in sorted(limits):
        for line, words in entries(after[path]):
            if remaining.get(words):
                del old[remaining[words].pop()]
            else:
                changed[path, line] = words

    was, now = ({place: re.findall(r"\w+", " ".join(words[1:]).casefold())
                 for place, words in items.items()} for items in (old, changed))
    # The length of an old entry goes to its best match or to none.
    matched = pair_changes(*({place: Counter(words) for place, words in items.items()}
                             for items in (was, now)))
    for (path, line), words in changed.items():
        origin = matched.get((path, line))
        previous = len(old[origin]) if origin and reworded(was[origin], now[path, line]) else 0
        limit = limits[path]
        if len(words) > max(previous, limit):
            yield excess(f"{path}:{line} entry", len(words), previous, limit)


def loosening(setting, old, new):
    return f"{setting} changed from {old} to {new} and needs the owner's word."


def groups(settings):
    return {group["name"]: group for group in settings["together"]}


def loosenings(old, now, before, after, renamed):
    if now["main"] != old["main"]:
        yield loosening("main", old["main"], now["main"])
    if now["default"] > old["default"]:
        yield loosening("default", old["default"], now["default"])
    for path in sorted(after):
        original = renamed.get(path, path)
        # A prefix can exempt new files without any change to the settings.
        if path not in before and path not in now["free"] and free(now, path):
            yield loosening(path, renamed.get(path, "new document"), "free")
        if original not in before:
            if path in now["documents"]:
                yield loosening(path, "new document", now["documents"][path])
            continue
        if original in old["documents"] or path in now["documents"]:
            was = old["documents"].get(original, old["default"])
            limit = now["documents"].get(path, now["default"])
            if limit > was:
                yield loosening(path, was, limit)
        was = old["entries"].get(original)
        limit = now["entries"].get(path)
        if was is not None and (limit is None or limit > was):
            yield loosening(f"{path} entries", was, "unlimited" if limit is None else limit)
    for key in ("only_warn", "free"):
        for path in sorted(now[key]):
            if renamed.get(path, path) not in old[key]:
                yield loosening(path, "limited", key)
    previous, current = groups(old), groups(now)
    moved = {was: path for path, was in renamed.items()}
    for name, group in previous.items():
        paths = current[name]["paths"] if name in current else []
        if any(not any(matches(moved.get(p, p), pattern) for pattern in paths)
               for p in group["paths"]):
            yield loosening(f"{name} paths", ", ".join(group["paths"]),
                            ", ".join(paths) or "removed")
    for name, group in current.items():
        grant = previous[name]["granted"] if name in previous else 0
        if group["granted"] > grant:
            yield loosening(f"{name} granted", grant, group["granted"])


def counted(number):
    return f"{number} {'word' if number == 1 else 'words'}"


def excess(name, size, previous, limit):
    remove = size - max(previous, limit)
    return f"{name}: {size} words (was {previous}, limit {limit}). Please take out {counted(remove)}."


def group_total(counts, paths):
    return sum(n for p, n in counts.items() if any(matches(p, path) for path in paths))


def check(before, after, old, now, *, advisory):
    renamed = renames(before, after)
    warnings = list(loosenings(old, now, before, after, renamed)) if old else []
    old_paths = {renamed.get(path, path) for path in now["entries"]}
    if old:
        old_paths.update(old["entries"])
    problems = list(entry_problems(before, after, old_paths, now["entries"]))
    over = grew = 0
    sizes = {p: len(text.split()) for p, text in after.items()}
    previous = {p: len(text.split()) for p, text in before.items()}
    for path, size in sorted(sizes.items()):
        original = renamed.get(path, path)
        was = previous.get(original, 0)
        if free(now, path):
            continue
        if not advisory and original not in before and path not in now["documents"]:
            problems.append(f"Give new document {path} its own limit or put it in free.")
            continue
        limit = now["documents"].get(path, now["default"])
        if size > limit:
            over += 1
            grew += size > was
        if path in now["only_warn"] and size > was:
            warnings.append(f"{path} grew from {was} to {counted(size)}. {now['only_warn'][path]}")
        elif size > max(limit, was):
            problems.append(excess(path, size, was, limit))

    prior = groups(old) if old else {}
    for group in now["together"]:
        name = group["name"]
        earlier = prior.get(name, {})
        size = group_total(sizes, group["paths"])
        was = group_total(previous, earlier.get("paths", group["paths"]))
        allowed = was + max(0, group["granted"] - earlier.get("granted", 0))
        if size > allowed:
            problems.append(excess(name, size, was, allowed))

    for message in warnings:
        print(f"Warning: {message}")
    for message in problems:
        print("Advice:" if advisory else "Failed:", message)
    total, total_before = sum(sizes.values()), sum(previous.values())
    if advisory and problems and total <= total_before:
        print(f"All documents together did not grow: {total_before} words before, {total} now. "
              "Text that only moved needs no cut, but this check cannot tell moved text from new.")
    else:
        print(f"All documents together: {counted(total_before)} before, {total} now.")
    for path, limit in sorted(now["entries"].items()):
        lines = [str(line) for line, words in entries(after[path]) if len(words) > limit]
        if lines:
            what, where = (("entry over its", "line") if len(lines) == 1 else
                           ("entries over their", "lines"))
            print(f"{path}: {len(lines)} {what} limit of {counted(limit)}, at {where} "
                  f"{', '.join(lines[:10])}{' and more' if len(lines) > 10 else ''}.")
    if not over:
        print("No document as a whole is over its limit.")
    elif over == 1:
        print("1 document over its limit. It grew." if grew else "1 document over its limit. It did not grow.")
    else:
        print(f"{over} documents over their limit, {grew} of them longer.")
    return bool(problems)


def separate_rows(lines):
    """Give each table row its own block, including tables without outer pipes."""
    separator = re.compile(r"[ \t]*\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)+\|?[ \t]*")
    table = False
    for index, line in enumerate(lines):
        if "|" not in line:
            table = False
        elif line.lstrip().startswith("|") or (
                index + 1 < len(lines) and separator.fullmatch(lines[index + 1])):
            table = True
        if table:
            yield ""
            if not separator.fullmatch(line):
                yield line.strip().strip("|")
            yield ""
        else:
            yield line


def sentences(text):
    """Compare prose across wrapping, list markers, links and inline markup."""
    text = "\n".join(separate_rows(list(prose_lines(text))))
    text = re.sub(r"(?m)^[ \t]*>[ \t]?", "", text)
    text = re.sub(r"(?m)^ {0,3}#{1,6}[ \t]+(.*)$", r"\n\n\1\n", text)
    text = re.sub(r"(?m)^[ \t]*(?:[-*+]|\d+[.)])[ \t]+", "\n\n", text)
    text = re.sub(r"!?\[([^\[\]]+)\]\((?:[^()\n]|\([^()]*\))*\)", r"\1", text)
    text = re.sub(r"(?<!\w)_+|_+(?!\w)|(?<!/)\*+|`+|~~", "", text)
    for block in re.split(r"\n\s*\n", text):
        flat = " ".join(block.split())
        for sentence in re.split(r"(?<=[.!?])\s+", flat):
            if sentence:
                yield sentence


def removed_sentences(before, after, settings):
    remaining = {s for text in after.values() for s in sentences(text)}
    for path, text in sorted(before.items()):
        if free(settings, path) or after.get(path) == text:
            continue
        lost = [s for s in dict.fromkeys(sentences(text)) if s not in remaining]
        if lost:
            print(path)
            for sentence in lost:
                print(f"  - {sentence}")


def run(args):
    root = Path(os.fsdecode(git("rev-parse", "--show-toplevel").rstrip(b"\n")))
    advisory = args.settings is None
    source = (args.settings or Path(__file__).with_suffix(".json")).resolve()
    settings_path = source.relative_to(root).as_posix() if root in source.parents else None
    head = revision(args.head) if args.head is not None else None
    if head:
        after, data = snapshot(root, head, settings_path)
    else:
        after, data = working_documents(root), None
    # Earlier revisions may predate the checker. Use the supplied file then.
    if data is None:
        data = source.read_bytes()
    now = read_settings(decode(source, data), source)
    try:
        # A stale name must not hide the very document the reviewer needs.
        validate(now, None if args.removed else after)
    except ValueError as error:
        print(f"Check {source}. {error}")
        if isinstance(now.get("advice"), str):
            print(now["advice"])
        return 1
    after = decode_documents(after, now)
    base = comparison_base(args.base, now["main"], head)
    before, previous = snapshot(root, base, settings_path, base=True)
    before = decode_documents(before)
    old = None
    if previous is not None:
        old = read_settings(previous.decode("utf-8", errors="replace"), f"{base}:{settings_path}")
        validate(old, None)
    if args.removed:
        removed_sentences(before, after, old or now)
        return 0
    if check(before, after, old, now, advisory=advisory):
        if now.get("advice"):
            print(now["advice"])
        return 0 if advisory else 1
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--settings", type=Path, help="Enforce the limits in this JSON file.")
    parser.add_argument("--base", metavar="REV", help="Compare against this commit directly.")
    parser.add_argument("--head", metavar="REV", help="Read this commit instead of the working files.")
    parser.add_argument("--removed", action="store_true", help="Show sentences that disappeared.")
    args = parser.parse_args()
    # A file name the terminal cannot show must not turn into an error.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    try:
        result = run(args)
    except (OSError, ValueError) as error:
        print(f"Cannot check documents. {error}", file=sys.stderr)
        result = 2
    return result


if __name__ == "__main__":
    sys.exit(main())
