"""Tiny YAML reader/writer for the simple config files in this repository.

This deliberately supports only dictionaries, lists, and scalar values used by
the checked-in configs. It avoids making PyYAML a base dependency for dry-runs.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path
from typing import Any


def _strip_comment(line: str) -> str:
    in_quote: str | None = None
    for idx, char in enumerate(line):
        if char in {"'", '"'}:
            in_quote = None if in_quote == char else char
        if char == "#" and in_quote is None:
            return line[:idx]
    return line


def _parse_scalar(value: str) -> Any:
    value = value.strip()
    if value == "":
        return {}
    if value in {"null", "None", "~"}:
        return None
    if value == "true":
        return True
    if value == "false":
        return False
    if value.startswith(("[", "{")):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return ast.literal_eval(value)
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    return value


def loads(text: str) -> dict[str, Any]:
    """Parse a small YAML subset into a dictionary."""

    root: dict[str, Any] = {}
    stack: list[tuple[int, Any]] = [(-1, root)]
    last_key_at_indent: dict[int, str] = {}

    for raw_line in text.splitlines():
        line = _strip_comment(raw_line).rstrip()
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        item = line.strip()

        while stack and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]

        if item.startswith("- "):
            key = last_key_at_indent.get(indent - 2)
            if len(stack) < 2 or key is None:
                raise ValueError(f"List item without list parent: {raw_line}")
            grandparent = stack[-2][1]
            if not isinstance(grandparent, dict):
                raise ValueError(f"List item without dict grandparent: {raw_line}")
            current = grandparent.get(key)
            if current == {}:
                current = []
                grandparent[key] = current
                stack[-1] = (stack[-1][0], current)
            elif current is None:
                current = []
                grandparent[key] = current
            if not isinstance(current, list):
                raise ValueError(f"Mixed list/dict value for {key}")
            body = item[2:].strip()
            if body == "":
                new_item = {}
                current.append(new_item)
                stack.append((indent, new_item))
            elif ":" in body and not body.startswith(("[", "{")):
                key_part, value_part = body.split(":", 1)
                new_item: dict[str, Any] = {key_part.strip(): _parse_scalar(value_part)}
                current.append(new_item)
                stack.append((indent, new_item))
                last_key_at_indent[indent] = key_part.strip()
            else:
                current.append(_parse_scalar(body))
            continue

        if ":" not in item:
            raise ValueError(f"Unsupported YAML line: {raw_line}")
        key, value = item.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not isinstance(parent, dict):
            raise ValueError(f"Cannot assign key {key} under list parent")
        if value == "":
            parent[key] = {}
            stack.append((indent, parent[key]))
            last_key_at_indent[indent] = key
        else:
            parent[key] = _parse_scalar(value)
            last_key_at_indent[indent] = key

    return root


def load(path: str | Path) -> dict[str, Any]:
    return loads(Path(path).read_text())


def _format_scalar(value: Any) -> str:
    if value is True:
        return "true"
    if value is False:
        return "false"
    if value is None:
        return "null"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, str):
        if value == "" or value.startswith((" ", "{", "[", "#")) or ":" in value:
            return json.dumps(value)
        return value
    return json.dumps(value, sort_keys=True)


def dumps(data: dict[str, Any], indent: int = 0) -> str:
    lines: list[str] = []
    prefix = " " * indent
    for key, value in data.items():
        if isinstance(value, dict):
            lines.append(f"{prefix}{key}:")
            lines.append(dumps(value, indent + 2))
        elif isinstance(value, list):
            lines.append(f"{prefix}{key}:")
            for item in value:
                if isinstance(item, dict):
                    lines.append(f"{prefix}  -")
                    lines.append(dumps(item, indent + 4))
                else:
                    lines.append(f"{prefix}  - {_format_scalar(item)}")
        else:
            lines.append(f"{prefix}{key}: {_format_scalar(value)}")
    return "\n".join(line for line in lines if line != "") + ("\n" if indent == 0 else "")


def dump(data: dict[str, Any], path: str | Path) -> None:
    Path(path).write_text(dumps(data))
