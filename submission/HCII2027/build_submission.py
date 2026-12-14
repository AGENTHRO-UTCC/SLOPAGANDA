"""Active v5 publication pipeline.

The Springer manuscript is authoritative. This entry point regenerates the
validated publication metrics, figures, tables, and abstract exports without
replacing the manuscript body with a legacy ReportLab draft.
"""
from pathlib import Path
import shutil
import importlib.util, subprocess, sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

def compile_springer():
    candidates = ["tectonic", r"C:\Users\HP OMEN\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe"]
    compiler = next((x for x in candidates if (x == "tectonic" and shutil.which(x)) or (x != "tectonic" and Path(x).exists())), None)
    if compiler is None: raise RuntimeError("No supported LaTeX compiler found; manuscript.tex was not replaced.")
    if compiler == "tectonic":
        subprocess.run([compiler, "--outdir", str(HERE), str(HERE / "manuscript.tex")], check=True)
    else:
        for _ in range(2):
            subprocess.run([compiler, "-interaction=nonstopmode", "-halt-on-error", "manuscript.tex"], cwd=HERE, check=False)
        bibtex = str(Path(compiler).with_name("bibtex.exe"))
        if Path(bibtex).exists(): subprocess.run([bibtex, "manuscript"], cwd=HERE, check=False)
        for _ in range(2):
            subprocess.run([compiler, "-interaction=nonstopmode", "-halt-on-error", "manuscript.tex"], cwd=HERE, check=False)
        if not (HERE / "manuscript.pdf").exists(): raise RuntimeError("Springer compilation did not produce manuscript.pdf")

def main():
    load(HERE / "build_v5_figures.py", "build_v5_figures").main()
    authoritative = (HERE / "manuscript_body_springer.tex").read_text(encoding="utf-8")
    (HERE / "manuscript_body.tex").write_text("% Non-authoritative TeX mirror generated from manuscript_body_springer.tex.\n" + authoritative, encoding="utf-8")
    compile_springer()
    load(HERE / "abstract" / "build_abstract.py", "build_abstract").main()
    print("Built v5 publication metrics, figures, tables, Springer manuscript, and abstract exports.")

if __name__ == "__main__": main()

