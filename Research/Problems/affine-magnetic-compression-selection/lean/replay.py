"""Compile and freshly kernel-check each supplied mathematical companion offline."""
import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
THEOREMS = {
    "MagneticNumerator": (("AffineCompressionCandidate.coefficient_lower", "MagneticCompressionSynthesis.weakNumerator_pos"),
                          ("propext", "Classical.choice", "Quot.sound")),
    "AEtherFlow.Finite.MagneticCompression": (("AEtherFlow.Finite.MagneticCompression.numerator_pos",),
                             ("propext", "Classical.choice", "Quot.sound")),
    "MaterialPoint": (("MagneticMaterialCandidate.interiorCertificate",), ()),
}

def checked(args, directory, environment):
    result = subprocess.run(args, cwd=directory, env=environment, capture_output=True,
                            text=True, timeout=300, check=True)
    return (result.stdout + result.stderr).strip()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", required=True, type=Path, help="Lean 4.34.0 executable with its sibling leanchecker.")
    parser.add_argument("--lake-dir", required=True, type=Path, help="Prepared matching project's .lake directory.")
    opts = parser.parse_args()
    compiler = opts.lean.expanduser().resolve()
    checker = compiler.with_name("leanchecker")
    lake = opts.lake_dir.expanduser().resolve()
    packages = sorted(lake.glob("packages/*/.lake/build/lib/lean"))
    if not (lake/"packages/mathlib/.lake/build/lib/lean/Mathlib").is_dir():
        parser.error("A locally built matching Mathlib is required.")
    with tempfile.TemporaryDirectory(prefix="magnetic-lean-") as temp:
        root = Path(temp)
        env = {k:v for k,v in os.environ.items() if not k.startswith(("LEAN_", "ELAN_"))}
        env["PATH"] = os.pathsep.join((str(compiler.parent), os.defpath))
        env["LEAN_PATH"] = os.pathsep.join(map(str,[root,lake/"build/lib/lean",*packages]))
        version = checked([compiler,"--version"],root,env)
        if "version 4.34.0," not in version:
            parser.error(f"Expected Lean 4.34.0. Observed {version}")
        print(version)
        for module, (names, axioms) in THEOREMS.items():
            relative = Path(*module.split(".")).with_suffix(".lean")
            source = root / relative
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(HERE/relative, source)
            checked([compiler, "-o", relative.with_suffix(".olean"), relative], root, env)
            test = root / "Check.lean"
            test.write_text(f"import {module}\n" + "".join(f"#print axioms {n}\n" for n in names),encoding="utf8")
            report = checked([compiler,test.name],root,env)
            expected = f"depends on axioms: [{', '.join(axioms)}]" if axioms else "does not depend on any axioms"
            if any(f"'{n}' {expected}" not in report for n in names):
                raise ValueError(f"Unexpected axiom inventory for {module}: {report}")
            checked([checker,"--fresh",module],root,env)
            print(report)
            print(f"Fresh kernel replay passed for {module}.")

if __name__ == "__main__":
    main()
