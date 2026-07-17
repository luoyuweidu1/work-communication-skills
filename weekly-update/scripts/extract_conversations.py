#!/usr/bin/env python3
"""Extract recent work-related exchanges from JSONL assistant conversations."""

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path


def get_messages(filepath):
    messages = []
    try:
        with filepath.open(encoding="utf-8") as handle:
            for line in handle:
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                role = obj.get("type", "")
                if role not in ("user", "assistant"):
                    continue
                content = obj.get("message", {}).get("content", "")
                if isinstance(content, list):
                    text = " ".join(
                        part.get("text", "")
                        for part in content
                        if isinstance(part, dict) and part.get("type") == "text"
                    )
                else:
                    text = str(content)
                if len(text.strip()) > 20:
                    messages.append({"role": role, "text": text.strip()})
    except OSError:
        pass
    return messages


def is_relevant(text):
    scaffolding = (
        "write my weekly update",
        "skill creator",
        "skill.md",
        "evals.json",
        "test case",
        "co-authored-by",
    )
    lowered = text.lower()
    return not any(phrase in lowered for phrase in scaffolding)


def summarize(messages, max_user_chars=800, max_pairs=6):
    pairs = []
    index = 0
    while index < len(messages) and len(pairs) < max_pairs:
        message = messages[index]
        if message["role"] == "user" and is_relevant(message["text"]):
            assistant_text = ""
            if index + 1 < len(messages) and messages[index + 1]["role"] == "assistant":
                assistant_text = messages[index + 1]["text"][:600]
                index += 1
            pairs.append(
                {"user": message["text"][:max_user_chars], "assistant": assistant_text}
            )
        index += 1
    return pairs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--projects-dir", required=True)
    parser.add_argument("--output", default="-")
    args = parser.parse_args()

    cutoff = datetime.now() - timedelta(days=args.days)
    root = Path(args.projects_dir).expanduser()
    results = []

    if root.exists():
        files = sorted(root.rglob("*.jsonl"), key=lambda path: path.stat().st_mtime, reverse=True)
        for filepath in files:
            if "subagents" in filepath.parts:
                continue
            modified = datetime.fromtimestamp(filepath.stat().st_mtime)
            if modified < cutoff:
                continue
            exchanges = summarize(get_messages(filepath))
            if exchanges:
                results.append(
                    {
                        "project": filepath.parent.name,
                        "modified": modified.strftime("%Y-%m-%d %H:%M"),
                        "exchanges": exchanges,
                    }
                )

    lines = [f"# Recent Conversations (past {args.days} days)", ""]
    lines.append(f"Found {len(results)} conversations with relevant content.")
    for conversation in results:
        lines.extend(
            [
                "",
                f"## Project: {conversation['project']} | Modified: {conversation['modified']}",
            ]
        )
        for number, pair in enumerate(conversation["exchanges"], 1):
            lines.extend(["", f"**Exchange {number}**", f"User: {pair['user']}"])
            if pair["assistant"]:
                lines.append(f"Assistant: {pair['assistant']}")

    output = "\n".join(lines) + "\n"
    if args.output == "-":
        print(output, end="")
    else:
        Path(args.output).write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()

