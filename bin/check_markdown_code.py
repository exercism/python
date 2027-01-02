#!/usr/bin/env python3
"""Validate Python and REPL examples in explicitly reviewed Markdown files."""

import argparse
import contextlib
import doctest
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import traceback

DEFAULT_CONFIG = Path("config/markdown-code.json")
PYTHON_TAGS = {"python", "python3", "py", "pycon"}
FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})([^\r\n]*)$")
ANNOTATION = re.compile(r"^\s*\[comment\]:\s*#\s*\(python-check:\s*(.*?)\)\s*$")


def issue(line, message, **details):
    return dict(line=line, message=message, **details)


def code_blocks(text):
    """Read fences, including Python nested inside Exercism admonitions."""
    blocks, errors, notes = [], [], []
    current = pending = None
    for number, line in enumerate(text.splitlines(keepends=True), 1):
        match = FENCE.match(line.rstrip("\r\n"))
        if current is not None:
            if (
                match
                and match[2][0] == current["marker"][0]
                and len(match[2]) >= len(current["marker"])
                and not match[3].strip()
            ):
                source = "".join(current.pop("lines"))
                current["source"] = source
                if current["tag"] in PYTHON_TAGS:
                    blocks.append(current)
                elif not current["tag"] and re.search(r"(?m)^\s*>>>", source):
                    errors.append(
                        issue(
                            current["line"], "REPL fence needs a python or pycon label"
                        )
                    )
                current = None
            else:
                indent = current["indent"]
                current["lines"].append(
                    line[len(indent) :] if line.startswith(indent) else line
                )
            continue

        annotation = ANNOTATION.match(line.rstrip("\r\n"))
        if annotation:
            if pending:
                errors.append(
                    issue(pending["line"], "annotation has no following Python block")
                )
            value = annotation[1]
            if value in {"run", "syntax"}:
                pending = dict(mode=value, reason="", line=number)
            elif value.startswith("skip:") and value[5:].strip():
                pending = dict(mode="skip", reason=value[5:].strip(), line=number)
            else:
                errors.append(
                    issue(number, "use python-check: run, syntax, or skip: <reason>")
                )
                pending = None
            continue
        if not match:
            if pending and line.strip():
                errors.append(
                    issue(
                        pending["line"],
                        "annotation must immediately precede a Python fence",
                    )
                )
                pending = None
            continue
        indent, marker, info = match.groups()
        tag = info.strip().split()[0].lower() if info.strip() else ""
        if (
            not tag
            and notes
            and marker[0] == notes[-1][0][0]
            and len(marker) >= len(notes[-1][0])
        ):
            notes.pop()
            continue
        if tag.startswith("exercism/"):
            if marker[0] != "~":
                errors.append(
                    issue(
                        number,
                        "Exercism admonitions require tilde fences, such as ~~~~exercism/note",
                    )
                )
            notes.append((marker, number))
            continue
        if pending and tag not in PYTHON_TAGS:
            errors.append(
                issue(pending["line"], "annotation must apply to a Python fence")
            )
            pending = None
        current = dict(
            line=number + 1,
            indent=indent,
            marker=marker,
            tag=tag,
            lines=[],
            mode=pending["mode"] if pending else "auto",
            reason=pending["reason"] if pending else "",
        )
        pending = None
    if current:
        errors.append(issue(current["line"] - 1, "unclosed code fence"))
    for _, number in notes:
        errors.append(issue(number, "unclosed Exercism admonition"))
    if pending:
        errors.append(
            issue(pending["line"], "annotation has no following Python block")
        )
    return blocks, errors


class ExampleRunner(doctest.DocTestRunner):
    """Keep diagnostics in Markdown coordinates rather than checker tracebacks."""

    def __init__(self, errors):
        super().__init__(verbose=False)
        self.errors = errors

    def report_failure(self, out, test, example, got):
        self.errors.append(
            issue(
                test.lineno + example.lineno + 1,
                "REPL output differs",
                expected=example.want,
                actual=got,
            )
        )

    def report_unexpected_exception(self, out, test, example, exc_info):
        self.errors.append(
            issue(
                test.lineno + example.lineno + 1,
                "".join(
                    traceback.format_exception_only(exc_info[0], exc_info[1])
                ).strip(),
            )
        )


def check_document(path):
    result = dict(repl=0, syntax=0, executed=0, skipped=0, errors=[], skips=[])
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        result["errors"].append(issue(1, str(error)))
        return result
    blocks, result["errors"] = code_blocks(text)
    namespace = {"__name__": "__main__", "__file__": str(path)}
    runner = ExampleRunner(result["errors"])
    for block in blocks:
        source, line, mode = block["source"], block["line"], block["mode"]
        if mode == "skip":
            result["skipped"] += 1
            result["skips"].append(issue(line, block["reason"]))
            continue
        if not source.strip():
            result["errors"].append(issue(line, "empty Python block"))
            continue
        repl = mode == "auto" and bool(re.search(r"(?m)^\s*>>>", source))
        if block["tag"] == "pycon" and not repl:
            result["errors"].append(issue(line, "pycon blocks require >>> prompts"))
            continue
        if repl:
            # Doctest ignores leading non-prompt text. Require that any prefix is
            # comments/whitespace so mixed plain Python is never silently lost.
            prefix = re.split(r"(?m)^\s*>>>", source, maxsplit=1)[0]
            if any(
                value.strip() and not value.lstrip().startswith("#")
                for value in prefix.splitlines()
            ):
                result["errors"].append(
                    issue(line, "plain code before >>> needs a separate Python block")
                )
                continue
            try:
                test = doctest.DocTestParser().get_doctest(
                    source, namespace, str(path), str(path), line - 1
                )
            except ValueError as error:
                message = str(error)
                location = re.search(r"\bline (\d+) of", message)
                error_line = line + int(location[1]) - 1 if location else line
                result["errors"].append(issue(error_line, message))
                continue
            # The parser copies globals. Use the document's actual dictionary so
            # functions from earlier setup blocks see later REPL assignments.
            test.globs = namespace
            outcome = runner.run(test, clear_globs=False, out=lambda value: None)
            result["repl"] += outcome.attempted
            result["skipped"] += sum(
                example.options.get(doctest.SKIP, False) for example in test.examples
            )
        else:
            try:
                code = compile(
                    "\n" * (line - 1) + source, str(path), "exec", dont_inherit=True
                )
                result["syntax"] += 1
                if mode == "run":
                    exec(code, namespace)
                    result["executed"] += 1
            except SyntaxError as error:
                result["errors"].append(
                    issue(error.lineno or line, f"{type(error).__name__}: {error.msg}")
                )
            except Exception as error:
                locations = [
                    frame.lineno
                    for frame in traceback.extract_tb(error.__traceback__)
                    if frame.filename == str(path)
                ]
                result["errors"].append(
                    issue(
                        locations[-1] if locations else line,
                        f"{type(error).__name__}: {error}",
                    )
                )
    return result


def check_file(path, timeout):
    try:
        worker = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--worker", str(path)],
            text=True,
            capture_output=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return dict(errors=[issue(1, f"examples timed out after {timeout:g} seconds")])
    if worker.returncode:
        detail = (
            worker.stderr.strip()
            or f"example worker exited with status {worker.returncode}"
        )
        return dict(errors=[issue(1, detail)])
    try:
        result = json.loads(worker.stdout)
    except json.JSONDecodeError:
        return dict(errors=[issue(1, "example worker returned an invalid result")])
    if worker.stderr:
        # Keep compiler warnings visible rather than hiding them in the worker.
        print(worker.stderr, end="", file=sys.stderr)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--worker", type=Path, help=argparse.SUPPRESS)
    options = parser.parse_args()
    if options.worker:
        # Example output must not corrupt the parent's structured result.
        with contextlib.redirect_stdout(io.StringIO()):
            result = check_document(options.worker)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    if sys.version_info[:2] != (3, 15):
        print(
            f"Use Python 3.15, matching CI; current interpreter is {sys.version.split()[0]}.",
            file=sys.stderr,
        )
        return 1
    try:
        config = json.loads(options.config.read_text(encoding="utf-8"))
        files = config["files"]
        timeout = config.get("timeout_seconds", 10)
        if (
            not isinstance(files, list)
            or not files
            or any(
                not isinstance(name, str)
                or not name.endswith(".md")
                or Path(name).is_absolute()
                or ".." in Path(name).parts
                for name in files
            )
        ):
            raise ValueError(
                "files must be a nonempty list of repository-relative Markdown paths"
            )
        if len(files) != len(set(files)):
            raise ValueError("configured files must be unique")
        if (
            isinstance(timeout, bool)
            or not isinstance(timeout, (int, float))
            or timeout <= 0
        ):
            raise ValueError("timeout_seconds must be positive")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"{options.config}: {error}", file=sys.stderr)
        return 1
    requested = {str(Path(name)) for name in options.files}
    if requested - set(files):
        print(
            f"Files outside reviewed scope: {', '.join(sorted(requested - set(files)))}. Add reviewed files to {options.config}.",
            file=sys.stderr,
        )
        return 1
    selected = [name for name in files if not requested or name in requested]
    totals = dict(repl=0, syntax=0, executed=0, skipped=0)
    failed = False
    for name in selected:
        result = check_file(Path(name), timeout)
        for key in totals:
            totals[key] += result.get(key, 0)
        for entry in result.get("skips", []):
            print(f"{name}:{entry['line']}: skipped: {entry['message']}")
        for error in result["errors"]:
            failed = True
            print(f"{name}:{error['line']}: {error['message']}", file=sys.stderr)
            for key, label in [("expected", "Expected"), ("actual", "Got")]:
                if key in error:
                    print(
                        f"  {label}:\n"
                        + "\n".join(
                            "    " + value
                            for value in (error[key] or "<no output>").splitlines()
                        ),
                        file=sys.stderr,
                    )

    def counted(number, noun):
        return f"{number} {noun}{'' if number == 1 else 's'}"

    print(
        f"Markdown Python: {counted(len(selected), 'file')}, "
        f"{counted(totals['repl'], 'REPL example')}, "
        f"{counted(totals['syntax'], 'Python block')} syntax-checked, "
        f"{counted(totals['executed'], 'setup block')} executed, "
        f"{totals['skipped']} skipped."
    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
