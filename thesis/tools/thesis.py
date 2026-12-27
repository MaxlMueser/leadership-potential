"""Prueft und baut die Thesis. Nur Standardbibliothek; `build` braucht pandoc.

    python thesis/tools/thesis.py status            # Stand je Abschnitt
    python thesis/tools/thesis.py check [--final] [datei ...]
    python thesis/tools/thesis.py build             # thesis/build/masterarbeit.docx
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "kapitel"
WORDS_PER_PAGE = 330  # Schaetzung fuer Times New Roman 12, Zeilenabstand 1,5
STATES = ("offen", "entwurf", "ueberarbeitet", "final")

COMMENT = re.compile(r"<!--.*?-->", re.S)
SECTION = re.compile(
    r"<!-- abschnitt: (?P<nr>[\d.]+) \| seiten: (?P<pages>[\d.]+) "
    r"\| status: (?P<state>\w+) \| wartet-auf: (?P<dep>.+?) -->"
)
MARKER = re.compile(r"\{\{(ERGEBNIS|SEITE|OFFEN|EIGENLEISTUNG)\b[^}]*\}\}")
CITEKEY = re.compile(r"(?<![\w.\\])@([A-Za-z][\w:-]*\w)")
FIRST_PERSON = re.compile(
    r"\b(ich|wir|mein(?:e[rmns]?)?|mir|mich|uns(?:er(?:e[rmns]?)?)?|man)\b", re.I
)


def blank(match: re.Match[str]) -> str:
    """Ersetzt einen Treffer durch Leerzeilen, damit Zeilennummern stimmen."""
    return "\n" * match.group().count("\n")


def prose(text: str) -> str:
    """Liefert den Text ohne Kommentare, Codebloecke und Zitate."""
    text = COMMENT.sub(blank, text)
    text = re.sub(r"```.*?```", blank, text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"[„“\"][^„“”\"\n]*[“”\"]", "", text)
    return re.sub(r"(?m)^>.*$", "", text)


def count_words(text: str) -> int:
    text = MARKER.sub("", prose(text))
    text = re.sub(r"(?m)^(#|\||:::).*$", "", text)
    return len(re.findall(r"\b\w[\w-]*\b", text))


def sections(text: str) -> list[dict[str, str | float | int]]:
    found = list(SECTION.finditer(text))
    result = []
    for i, m in enumerate(found):
        end = found[i + 1].start() if i + 1 < len(found) else len(text)
        body = text[m.end() : end]
        result.append(
            {
                "nr": m["nr"],
                "pages": float(m["pages"]),
                "state": m["state"],
                "dep": m["dep"],
                "words": count_words(body),
                "markers": len(MARKER.findall(COMMENT.sub("", body))),
            }
        )
    return result


def heading_errors(text: str) -> list[str]:
    """Findet einzelne Unterpunkte und mehr als vier Ebenen."""
    errors = []
    stack: dict[int, list[str]] = {}
    clean = re.sub(r"```.*?```", blank, COMMENT.sub(blank, text), flags=re.S)

    def close(level: int) -> None:
        for deeper in [k for k in stack if k > level]:
            if len(stack[deeper]) == 1:
                errors.append(f"einzelner Unterpunkt: {stack[deeper][0]!r}")
            del stack[deeper]

    for m in re.finditer(r"(?m)^(#+) (.+)$", clean):
        level = len(m[1])
        if level > 4:
            errors.append(f"mehr als vier Ebenen: {m[2]!r}")
        close(level)
        if level > 1:
            stack.setdefault(level, []).append(m[2])
    close(1)
    return errors


def check_file(path: Path, keys: set[str], final: bool) -> tuple[list[str], list[str]]:
    text = path.read_text(encoding="utf-8")
    errors = heading_errors(text)
    warnings: list[str] = []
    visible = COMMENT.sub(blank, text)
    for key in sorted(set(CITEKEY.findall(visible)) - keys):
        errors.append(f"unbekannter Zitierschluessel @{key}")
    for no, line in enumerate(prose(text).splitlines(), 1):
        for m in FIRST_PERSON.finditer(line):
            warnings.append(f"Zeile {no}: Ich-, Wir- oder man-Form ({m[0]!r})")
    kinds: dict[str, int] = {}
    for m in MARKER.finditer(visible):
        kinds[m[1]] = kinds.get(m[1], 0) + 1
    if kinds:
        summary = ", ".join(f"{k} {v}" for k, v in sorted(kinds.items()))
        (errors if final else warnings).append(f"offene Marker: {summary}")
    for s in sections(text):
        if s["state"] not in STATES:
            errors.append(f"{s['nr']}: unbekannter Status {s['state']!r}")
        if s["state"] == "offen":
            if final:
                errors.append(f"{s['nr']}: noch nicht geschrieben")
            continue
        target = float(s["pages"]) * WORDS_PER_PAGE
        if not 0.75 * target <= int(s["words"]) <= 1.25 * target:
            warnings.append(f"{s['nr']}: {s['words']} Woerter, Ziel rund {target:.0f}")
    return errors, warnings


def bib_keys() -> set[str]:
    text = (ROOT / "literatur.bib").read_text(encoding="utf-8")
    return set(re.findall(r"(?m)^@\w+\{([^,\s]+),", text))


def cmd_status() -> int:
    print("| Abschnitt | Status | Woerter | Ziel | Marker | wartet auf |")
    print("|---|---|---|---|---|---|")
    done = total = 0.0
    for path in sorted(CHAPTERS.glob("*.md")):
        for s in sections(path.read_text(encoding="utf-8")):
            target = float(s["pages"]) * WORDS_PER_PAGE
            total += target
            done += int(s["words"])
            name = "Abstract" if s["nr"] == "0" else s["nr"]
            print(
                f"| {name} | {s['state']} | {s['words']} | {target:.0f} "
                f"| {s['markers']} | {s['dep']} |"
            )
    print(f"\nGesamt: {done:.0f} von rund {total:.0f} Woertern")
    return 0


def cmd_check(files: list[str], final: bool) -> int:
    keys = bib_keys()
    paths = [Path(f) for f in files] or sorted(CHAPTERS.glob("*.md"))
    failed = False
    for path in paths:
        errors, warnings = check_file(path, keys, final)
        failed |= bool(errors)
        for e in errors:
            print(f"FEHLER  {path.name}: {e}")
        for w in warnings:
            print(f"HINWEIS {path.name}: {w}")
    print("Ergebnis:", "FEHLER" if failed else "ok")
    return int(failed)


def raw(xml: str) -> str:
    return f"\n\n```{{=openxml}}\n{xml}\n```\n\n"


TOC = raw(
    '<w:p><w:pPr><w:pageBreakBefore/></w:pPr><w:r><w:rPr><w:b/></w:rPr>'
    "<w:t>Gliederung</w:t></w:r></w:p>"
    '<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
    '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-4" \\h \\z \\u </w:instrText></w:r>'
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
    "<w:r><w:t>In Word: Rechtsklick, Felder aktualisieren</w:t></w:r>"
    '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
)


def section_break(kind: str) -> str:
    return raw(f'<w:p><w:pPr><w:sectPr><w:type w:val="{kind}"/></w:sectPr></w:pPr></w:p>')


def fix_sections(path: Path) -> None:
    """Uebertraegt Raender und Kopfzeile der Vorlage auf alle Abschnitte."""
    tmp = path.with_suffix(".tmp")
    with zipfile.ZipFile(path) as src, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "word/document.xml":
                xml = data.decode("utf-8")
                found = list(re.finditer(r"<w:sectPr\b[^>]*>(.*?)</w:sectPr>", xml, re.S))
                last = found[-1][1]
                refs = "".join(re.findall(r"<w:(?:header|footer)Reference\b[^>]*/>", last))
                size = "".join(re.findall(r"<w:pg(?:Sz|Mar)\b[^>]*/>", last))
                numbers = (
                    '<w:pgNumType w:fmt="upperRoman" w:start="1"/>',
                    '<w:pgNumType w:fmt="decimal" w:start="1"/>',
                    '<w:pgNumType w:fmt="upperRoman"/>',
                )
                for m, number in reversed(list(zip(found, numbers, strict=True))):
                    new = (
                        f'<w:sectPr>{refs}<w:type w:val="nextPage"/>{size}{number}</w:sectPr>'
                    )
                    xml = xml[: m.start()] + new + xml[m.end() :]
                data = xml.encode("utf-8")
            dst.writestr(item, data)
    tmp.replace(path)


def cmd_build() -> int:
    if shutil.which("pandoc") is None:
        print("pandoc fehlt. Installation: https://pandoc.org/installing.html", file=sys.stderr)
        return 2
    read = {p.stem[:2]: p.read_text(encoding="utf-8") for p in CHAPTERS.glob("*.md")}
    body = "\n\n".join(read[k] for k in sorted(read) if k not in ("00", "09"))
    text = (
        read["00"] + TOC + section_break("nextPage") + body + section_break("nextPage")
        + read["09"] + "\n\n# Literaturverzeichnis {.unnumbered}\n\n::: {#refs}\n:::\n"
    )
    text = COMMENT.sub("", text)
    out = ROOT / "build" / "masterarbeit.docx"
    out.parent.mkdir(exist_ok=True)
    subprocess.run(
        [
            "pandoc", "-f", "markdown+smart", "-o", str(out), "--number-sections",
            "--citeproc", f"--bibliography={ROOT / 'literatur.bib'}",
            f"--csl={ROOT / 'apa.csl'}", f"--reference-doc={ROOT / 'vorlage.docx'}",
            f"--resource-path={ROOT / 'abbildungen'}", "-M", "lang=de-DE",
        ],
        input=text, encoding="utf-8", check=True,
    )
    fix_sections(out)
    left = len(MARKER.findall(text))
    print(f"{out} geschrieben, {left} offene Marker")
    return 0


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    chk = sub.add_parser("check")
    chk.add_argument("--final", action="store_true")
    chk.add_argument("files", nargs="*")
    sub.add_parser("build")
    args = parser.parse_args()
    if args.cmd == "status":
        return cmd_status()
    if args.cmd == "check":
        return cmd_check(args.files, args.final)
    return cmd_build()


if __name__ == "__main__":
    sys.exit(main())
