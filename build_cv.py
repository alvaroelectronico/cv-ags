"""Compila main.tex a PDF. Usa latexmk si está disponible; si no, pdflatex."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MAIN_TEX = ROOT / "main.tex"
AUX_EXTENSIONS = (
    ".aux", ".log", ".out", ".toc", ".lof", ".lot",
    ".fls", ".fdb_latexmk", ".synctex.gz", ".bbl", ".blg", ".nav", ".snm",
)
LATEXMK_ENGINE_FLAGS = {
    "pdflatex": "-pdf",
    "xelatex": "-pdfxe",
    "lualatex": "-pdflua",
}


def run(cmd: list[str], cwd: Path, log_path: Path) -> None:
    result = subprocess.run(cmd, cwd=cwd)
    if result.returncode != 0:
        sys.exit(
            f"\n[build_cv] {cmd[0]} falló con código {result.returncode}. "
            f"Revisa {log_path}."
        )


def latexmk_is_usable() -> bool:
    if shutil.which("latexmk") is None:
        return False
    try:
        result = subprocess.run(
            ["latexmk", "-version"],
            capture_output=True,
            timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return result.returncode == 0


def build_with_latexmk(engine: str, tex_file: Path, output_dir: Path) -> None:
    engine_flag = LATEXMK_ENGINE_FLAGS.get(engine)
    if engine_flag is None:
        sys.exit(f"[build_cv] Motor no soportado por latexmk: {engine}")
    cmd = [
        "latexmk",
        engine_flag,
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-file-line-error",
        f"-output-directory={output_dir}",
        tex_file.name,
    ]
    print(f"[build_cv] Compilando con latexmk ({engine})...")
    run(cmd, cwd=tex_file.parent, log_path=output_dir / f"{tex_file.stem}.log")


def build_with_pdflatex(engine: str, tex_file: Path, output_dir: Path, passes: int) -> None:
    cmd = [
        engine,
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-file-line-error",
        f"-output-directory={output_dir}",
        tex_file.name,
    ]
    log_path = output_dir / f"{tex_file.stem}.log"
    for i in range(1, passes + 1):
        print(f"[build_cv] Pasada {i}/{passes} con {engine}...")
        run(cmd, cwd=tex_file.parent, log_path=log_path)


def clean_aux(output_dir: Path, stem: str) -> None:
    for ext in AUX_EXTENSIONS:
        path = output_dir / f"{stem}{ext}"
        if path.exists():
            path.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description="Compila main.tex a PDF.")
    parser.add_argument(
        "--engine",
        default="pdflatex",
        choices=sorted(LATEXMK_ENGINE_FLAGS),
        help="Motor LaTeX. Por defecto: pdflatex.",
    )
    parser.add_argument(
        "--output-dir",
        default="build",
        help="Directorio de salida relativo al proyecto. Por defecto: build.",
    )
    parser.add_argument(
        "--passes",
        type=int,
        default=2,
        help="Pasadas en el fallback sin latexmk. Por defecto: 2.",
    )
    parser.add_argument(
        "--no-latexmk",
        action="store_true",
        help="Fuerza el fallback directo al motor aunque latexmk esté disponible.",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Elimina archivos auxiliares al terminar y deja solo el PDF.",
    )
    args = parser.parse_args()

    if not MAIN_TEX.exists():
        sys.exit(f"[build_cv] No se encontró {MAIN_TEX}")

    output_dir = (ROOT / args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    use_latexmk = not args.no_latexmk and latexmk_is_usable()
    if use_latexmk:
        build_with_latexmk(args.engine, MAIN_TEX, output_dir)
    else:
        if shutil.which(args.engine) is None:
            sys.exit(
                f"[build_cv] No se encontró '{args.engine}' ni un 'latexmk' "
                "funcional en el PATH. Instala una distribución LaTeX "
                "(MiKTeX, TeX Live)."
            )
        if not args.no_latexmk and shutil.which("latexmk") is not None:
            print(
                "[build_cv] latexmk presente pero no operativo "
                "(¿falta Perl?). Usando "
                f"{args.engine} directamente."
            )
        build_with_pdflatex(args.engine, MAIN_TEX, output_dir, args.passes)

    pdf_path = output_dir / f"{MAIN_TEX.stem}.pdf"
    if not pdf_path.exists():
        sys.exit(f"[build_cv] No se generó el PDF esperado: {pdf_path}")

    if args.clean:
        clean_aux(output_dir, MAIN_TEX.stem)

    print(f"[build_cv] PDF generado en: {pdf_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
