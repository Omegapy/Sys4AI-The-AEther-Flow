"""Reproduce the edition PDF with native Typst, the frozen creation time and selected fonts."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--typst", default="typst", help="Typst 0.15.1 executable or command on PATH")
    parser.add_argument("--fonts", type=Path, help="Directory containing the exact 17 font files from typeset-profile.json. Without it, use the binary's embedded fonts.")
    parser.add_argument("--output", type=Path, required=True, help="A new file, outside the reading folder")
    args = parser.parse_args()
    profile = json.loads((HERE / "typeset-profile.json").read_bytes())
    output = args.output.resolve()
    if output.exists() or output.is_relative_to(HERE):
        parser.error("Choose a new output file outside this reading folder.")
    compiler = shutil.which(args.typst)
    if not compiler:
        parser.error("Typst is unavailable. Supply --typst /path/to/typst.")
    version = subprocess.check_output([compiler,"--version"],text=True).strip()
    if version != profile["typst_version"]:
        parser.error("This edition requires "+profile["typst_version"]+" for byte comparison.")
    fonts = ["--ignore-system-fonts"]
    if args.fonts:
        for row in profile["fonts"]:
            if digest(args.fonts/row["name"]) != row["sha256"]:
                parser.error("Different font: " + row["name"])
        fonts.extend(["--ignore-embedded-fonts","--font-path",str(args.fonts.resolve())])
    with tempfile.TemporaryDirectory() as temporary:
        empty=Path(temporary)/"packages";empty.mkdir()
        target=Path(temporary)/"article.pdf"
        compiled = subprocess.run([compiler,"compile",*fonts,"--package-path",str(empty),"--package-cache-path",str(empty),
            "--creation-timestamp",str(profile["creation_timestamp"]),"--root",str(HERE),str(HERE/"note.typ"),str(target)],
            capture_output=True,text=True,check=True)
        if compiled.stderr or digest(target)!=profile["pdf_sha256"]:
            raise ValueError("The compiled PDF differs from this edition: "+compiled.stderr)
        with target.open("rb") as src, output.open("xb") as dst:
            shutil.copyfileobj(src,dst)
    print(json.dumps({"typst":version,"font_mode":"declared local fonts" if args.fonts else "compiler embedded fonts",
                      "creation_timestamp":profile["creation_timestamp"],"pdf_sha256":digest(output)},indent=2))


if __name__=="__main__":
    main()
