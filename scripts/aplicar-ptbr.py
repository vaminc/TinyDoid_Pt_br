#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2027 vaminc
r"""Aplica a traducao pt-BR ao executavel oficial do Tinydroid 0.11.5 (Windows).

Uso:
    python scripts/aplicar-ptbr.py --exe CAMINHO\tinydroid-v0.11.5.exe
    python scripts/aplicar-ptbr.py --exe CAMINHO\tinydroid-v0.11.5.exe --out CAMINHO\saida.exe

O script NAO baixa nem distribui o Tinydroid. Baixe o ZIP oficial da versao 0.11.5 em
https://github.com/zhinea/tinydroid/releases/tag/v0.11.5, extraia tudo e aponte --exe
para o tinydroid-v0.11.5.exe original.

O que ele faz:
  - confere o SHA-256 do executavel original (v0.11.5);
  - localiza a tabela de idioma zh-CN embutida (26.971 bytes);
  - substitui essa tabela pela traducao pt-BR de lang/pt-BR.txt, com o mesmo tamanho;
  - grava uma copia (por padrao <nome>-ptbr.exe) e nunca altera o arquivo de entrada.

Resultado esperado com o lang/pt-BR.txt deste repositorio: SHA-256
88aa9a9378b4fb0dec90b1518791c223546f2ebb81cb2e470ae266721c57e81d.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import pathlib
import re
import sys

ORIGINAL_SHA256 = "2035c381c9cf29477d0e88c756f5b0a9f5a50f51f13d9f76e729f3fa45cb31f0"
ZH_TABLE_SHA256 = "0d73b6edd8d1e47b229adc9589dc2222871ed8f8854f10c47e69c98ee4b8a9ff"
EXPECTED_OUTPUT_SHA256 = "88aa9a9378b4fb0dec90b1518791c223546f2ebb81cb2e470ae266721c57e81d"
ZH_TAG = b"zh-CN"
PT_TAG = b"pt-BR"
ZH_HEADER = b"# Simplified Chinese (China)"
ZH_TABLE_LEN = 26971
EXPECTED_PAIRS = 359
FORBIDDEN = set('"<&')
HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_LANG = HERE.parent / "lang" / "pt-BR.txt"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_pairs(path: pathlib.Path) -> list[tuple[str, str]]:
    """Le pares ingles/portugues; ignora linhas vazias e comentarios (#)."""
    pairs: list[tuple[str, str]] = []
    pending: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        pending.append(line)
        if len(pending) == 2:
            pairs.append((pending[0], pending[1]))
            pending = []
    if pending:
        raise SystemExit(f"erro: {path} termina com uma linha sem par")
    return pairs


def placeholders(text: str) -> list[tuple[str, int]]:
    return [(m.group(1), len(m.group(2).split("|")) if m.group(2) else 0)
            for m in re.finditer(r"\{(\d+)(?:\|([^}]*))?\}", text)]


def build_table(pairs: list[tuple[str, str]], lang_path: pathlib.Path) -> bytes:
    if len(pairs) != EXPECTED_PAIRS:
        raise SystemExit(f"erro: {len(pairs)} pares em {lang_path}; o esperado e {EXPECTED_PAIRS}")
    for i, (en, pt) in enumerate(pairs):
        if not pt.strip():
            raise SystemExit(f"erro: traducao vazia no par {i}: {en!r}")
        bad = sorted(set(pt) & FORBIDDEN)
        if bad:
            raise SystemExit(f"erro: caractere proibido {bad} na traducao do par {i}")
        if placeholders(en) != placeholders(pt):
            raise SystemExit(f"erro: placeholders diferentes no par {i}: {en!r} -> {pt!r}")
    body = "".join(f"{en}\n{pt}\n" for en, pt in pairs).encode("utf-8")
    if len(body) > ZH_TABLE_LEN:
        raise SystemExit(f"erro: a traducao ocupa {len(body)} bytes; o limite e {ZH_TABLE_LEN}")
    return body + b"#" * (ZH_TABLE_LEN - len(body))


def locate_zh_table(data: bytes) -> int:
    """Devolve o deslocamento da tag zh-CN; logo depois vem o conteudo da tabela."""
    hits: list[int] = []
    start = 0
    while True:
        i = data.find(ZH_TAG, start)
        if i < 0:
            break
        if data[i + len(ZH_TAG):i + len(ZH_TAG) + len(ZH_HEADER)] == ZH_HEADER:
            hits.append(i)
        start = i + 1
    if len(hits) != 1:
        raise SystemExit("erro: nao foi possivel localizar a tabela zh-CN neste executavel")
    tag = hits[0]
    content = tag + len(ZH_TAG)
    if sha256(data[content:content + ZH_TABLE_LEN]) != ZH_TABLE_SHA256:
        raise SystemExit("erro: a tabela zh-CN encontrada nao e a da versao 0.11.5")
    return tag


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Aplica a traducao pt-BR ao executavel do Tinydroid 0.11.5 (copia o arquivo).")
    ap.add_argument("--exe", required=True, type=pathlib.Path, help="tinydroid-v0.11.5.exe original")
    ap.add_argument("--out", type=pathlib.Path, help="arquivo de saida (padrao: <nome>-ptbr.exe ao lado do original)")
    ap.add_argument("--lang", type=pathlib.Path, default=DEFAULT_LANG, help="arquivo de traducao (padrao: lang/pt-BR.txt)")
    ap.add_argument("--forcar", action="store_true", help="sobrescrever a saida se ja existir")
    args = ap.parse_args()

    exe = args.exe.resolve()
    if not exe.is_file():
        raise SystemExit(f"erro: arquivo nao encontrado: {exe}")
    out = (args.out.resolve() if args.out else exe.with_name(exe.stem + "-ptbr" + exe.suffix))
    if out == exe:
        raise SystemExit("erro: a saida nao pode ser o mesmo arquivo da entrada; o original e preservado")
    if out.exists() and not args.forcar:
        raise SystemExit(f"erro: {out} ja existe; use --out outro_nome.exe ou --forcar")

    data = exe.read_bytes()
    digest = sha256(data)
    if digest != ORIGINAL_SHA256:
        if digest == EXPECTED_OUTPUT_SHA256:
            raise SystemExit("erro: este executavel ja esta com o patch pt-BR")
        raise SystemExit(
            "erro: o executavel nao e o tinydroid-v0.11.5.exe original (SHA-256 diferente).\n"
            f"  esperado: {ORIGINAL_SHA256}\n  obtido:   {digest}"
        )

    tag = locate_zh_table(data)
    content = tag + len(ZH_TAG)
    table = build_table(read_pairs(args.lang), args.lang)
    patched = data[:tag] + PT_TAG + table + data[content + ZH_TABLE_LEN:]
    if len(patched) != len(data):
        raise SystemExit("erro interno: o tamanho do arquivo mudou")
    new_digest = sha256(patched)

    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_bytes(patched)
    os.replace(tmp, out)

    print("Tinydroid 0.11.5 -> pt-BR")
    print(f"  entrada:  {exe}")
    print(f"  saida:    {out}")
    print(f"  tamanho:  {len(patched)} bytes (inalterado)")
    print(f"  SHA-256:  {new_digest}")
    if new_digest == EXPECTED_OUTPUT_SHA256:
        print("  hash confere com a saida de referencia.")
    else:
        print("  aviso: hash diferente da referencia (a traducao pode ter sido editada).")
    print("  O executavel de entrada nao foi alterado.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        raise SystemExit(1)
