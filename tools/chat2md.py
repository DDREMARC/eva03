#!/usr/bin/env python3
"""Saca un chat de la exportacion oficial de Claude a Markdown.

Uso:
  python tools/chat2md.py <export.zip | carpeta | conversations.json> --list
  python tools/chat2md.py <export.zip | carpeta | conversations.json> eva03
  python tools/chat2md.py <...> eva03 -o chats/eva03.md

Busca por nombre (sin importar mayusculas) o por parte del uuid.
"""
import argparse
import json
import sys
import zipfile
from pathlib import Path


def load_conversations(src: Path):
    if src.is_dir():
        src = src / "conversations.json"
    if src.suffix.lower() == ".zip":
        with zipfile.ZipFile(src) as z:
            with z.open("conversations.json") as f:
                return json.load(f)
    with open(src, encoding="utf-8") as f:
        return json.load(f)


def message_text(msg):
    parts = []
    for block in msg.get("content") or []:
        if block.get("type") == "text" and block.get("text"):
            parts.append(block["text"])
    if parts:
        return "\n\n".join(parts)
    return msg.get("text", "")


def to_markdown(conv):
    out = [f"# {conv.get('name') or '(sin nombre)'}", ""]
    out.append(f"- uuid: {conv.get('uuid')}")
    out.append(f"- creado: {conv.get('created_at')}")
    out.append(f"- actualizado: {conv.get('updated_at')}")
    out.append("")
    for msg in conv.get("chat_messages", []):
        who = "Usuario" if msg.get("sender") == "human" else "Claude"
        out.append(f"## {who} ({msg.get('created_at', '')})")
        out.append("")
        out.append(message_text(msg))
        for att in msg.get("attachments") or []:
            out.append("")
            out.append(f"> adjunto: {att.get('file_name', '?')}")
            if att.get("extracted_content"):
                out.append("")
                out.append("```")
                out.append(att["extracted_content"])
                out.append("```")
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("query", nargs="?")
    ap.add_argument("--list", action="store_true", help="lista todos los chats")
    ap.add_argument("-o", "--out", help="archivo de salida (por defecto stdout)")
    args = ap.parse_args()

    convs = load_conversations(Path(args.source))

    if args.list or not args.query:
        for c in sorted(convs, key=lambda c: c.get("updated_at") or "", reverse=True):
            print(f"{(c.get('updated_at') or '')[:10]}  {c.get('uuid', '')[:8]}  {c.get('name') or '(sin nombre)'}")
        return

    q = args.query.lower()
    hits = [c for c in convs if q in (c.get("name") or "").lower() or (c.get("uuid") or "").startswith(q)]
    if not hits:
        sys.exit(f"No hay chats que coincidan con '{args.query}'. Usa --list para ver los nombres.")

    md = "\n\n---\n\n".join(to_markdown(c) for c in hits)
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8")
        print(f"{len(hits)} chat(s) guardado(s) en {out}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(md)


if __name__ == "__main__":
    main()
