"""Rebuild the seven Lean declarations in the six published Æther-Flow papers.

Read proof sources and dependency revisions from the selected Git commit. The
only prepared inputs are Lean and the ordinary Lake package build directory.
The working repository can be a bare clone. No Task or research-owner records
are needed for this proof-only check.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


COMMIT = "9ffd317c87a6cd07172a39df55a67d5ab7fb786c"
PROOFS = (
    ("flow-symmetry-conformal-geometry", "AEtherFlow.Countermodels.RegularFlowConformal", "AEtherFlow.Countermodels.RegularFlowConformal.noConformalNonzeroRows"),
    ("flow-symmetry-conformal-geometry", "AEtherFlow.Countermodels.RegularFlowRealMatrix", "AEtherFlow.Countermodels.RegularFlowRealMatrix.noRealMatrixConformal"),
    ("gr-observer-flow", "AEtherFlow.GRBenchmark.VacuumObserverBoost", "AEtherFlow.GRBenchmark.VacuumObserverBoost.noTimelikeFixedBoost"),
    ("affine-scalar-rank-crossing", "AEtherFlow.GRBenchmark.AffineScalarRank", "AEtherFlow.GRBenchmark.AffineScalarRank.curvatureResponse_involutive"),
    ("affine-polarization-arrivals", "AEtherFlow.GRBenchmark.AffineMagneticOptics", "AEtherFlow.GRBenchmark.MagneticWaveSymbol.electricSymbol_factorization"),
    ("affine-clock-display-detuning", "AEtherFlow.GRBenchmark.AffineClockDisplay", "AEtherFlow.GRBenchmark.AffineClockDisplay.detuned_energy_forces_and_readout"),
    ("vacuum-chronology-clock-rigidity", "AEtherFlow.GRBenchmark.VacuumClockRigidity", "AEtherFlow.GRBenchmark.VacuumClockRigidity.centered_clock_data_determine_jet"),
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def git(repo, *args):
    return subprocess.check_output(["git","-C",str(repo),*args],timeout=150)


def blob(repo, path):
    return git(repo,"show",COMMIT+":"+path)


def executable(name):
    found=shutil.which(name)
    if found is None:
        raise ValueError("Cannot find executable "+name)
    return Path(found).absolute()


def native(tool, args, scratch, env, expected_success=True):
    result=subprocess.run([str(tool),*map(str,args)],cwd=scratch,env=env,
                          stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=480)
    if (result.returncode==0)!=expected_success:
        raise RuntimeError(f"{tool.name} {args} returned {result.returncode}: {result.stdout[-1600:]}")
    return result.stdout


def official_libraries(repo, packages):
    manifest=json.loads(blob(repo,"aether-flow-ontology/lean/lake-manifest.json"))
    libs=[]
    pins={}
    for item in manifest["packages"]:
        name=item["name"]
        if Path(name).name!=name:
            raise ValueError("Invalid package name in the public manifest")
        path=(packages/name).resolve()
        observed=git(path,"rev-parse","--show-toplevel","HEAD").decode().splitlines()
        if Path(observed[0]).resolve()!=path or observed[1]!=item["rev"]:
            raise ValueError("Different upstream source revision for "+name)
        library=path/".lake/build/lib/lean"
        if library.is_dir():
            if (library/"AEtherFlow").exists():
                raise ValueError("An upstream library unexpectedly supplies an AEtherFlow namespace")
            libs.append(library)
        pins[name]=item["rev"]
    if not any("mathlib" in p.parts for p in libs):
        raise ValueError("The pinned upstream Mathlib libraries must be built or fetched first.")
    return libs,pins


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,default=Path.cwd(),help="Git checkout or bare clone containing the paper commit")
    parser.add_argument("--packages",type=Path,required=True,help="Lake's upstream .lake/packages directory from the public pinned project")
    parser.add_argument("--lean",default="lean")
    parser.add_argument("--leanchecker",default=None,help="Defaults to leanchecker beside the chosen compiler")
    args=parser.parse_args()
    repo=args.repo.resolve()
    if git(repo,"rev-parse","--verify",COMMIT+"^{commit}").decode().strip()!=COMMIT:
        raise ValueError("Paper commit differs")
    # Ask the launcher for the selected toolchain before isolating the build.
    # This also resolves the familiar elan shim to the real Lean distribution.
    launcher=executable(args.lean)
    prefix=Path(subprocess.check_output([str(launcher),"--print-prefix"],text=True).strip()).resolve()
    suffix=".exe" if os.name=="nt" else ""
    lean=executable(str(prefix/"bin"/("lean"+suffix)))
    checker=executable(args.leanchecker or str(prefix/"bin"/("leanchecker"+suffix)))
    requested=blob(repo,"aether-flow-ontology/lean/lean-toolchain").decode().strip().split(":v")[-1]
    version=subprocess.check_output([str(lean),"--version"],text=True).strip()
    if not re.search(r"version "+re.escape(requested)+r"[, )]",version):
        raise ValueError(f"Expected Lean {requested}, found {version}")
    libs,pins=official_libraries(repo,args.packages)
    rows=[]
    with tempfile.TemporaryDirectory(prefix="aether-public-proofs-") as directory:
        work=Path(directory).resolve()
        env={"LANG":"en_US.UTF-8","PATH":os.pathsep.join((str(lean.parent),os.defpath)),
             "TMPDIR":str(work),"HOME":str(work),"XDG_DATA_HOME":str(work),"XDG_CACHE_HOME":str(work),
             "LEAN_SYSROOT":str(prefix),"LEAN_PATH":os.pathsep.join(map(str,[work,*libs]))}
        probe=work/"Missing.lean"
        probe.write_text("import "+PROOFS[0][1]+"\n",encoding="utf-8")
        rejected=native(lean,[probe.name],work,env,expected_success=False)
        if "AEtherFlow" not in rejected or not any(w in rejected for w in ("unknown module","does not exist","not found")):
            raise RuntimeError("The empty-module control failed for an unrelated reason: "+rejected)
        for slug,module,declaration in PROOFS:
            rel=Path(*module.split(".")).with_suffix(".lean")
            sourcepath="Research/Problems/"+slug+"/lean/"+rel.as_posix()
            data=blob(repo,sourcepath)
            source=work/rel
            source.parent.mkdir(parents=True,exist_ok=True)
            source.write_bytes(data)
            core_only=module=="AEtherFlow.Countermodels.RegularFlowConformal"
            active_env={**env,"LEAN_PATH":str(work)} if core_only else env
            native(lean,["-o",rel.with_suffix(".olean"),rel],work,active_env)
            native(checker,["--fresh",module],work,active_env)
            rows.append({"paper":slug,"module":module,"source":{"path":sourcepath,"sha256":hashlib.sha256(data).hexdigest()},
                         "declaration":declaration,"compiled":True,"fresh_kernel":True,
                         "dependency_scope":"Lean core only" if core_only else "Pinned public Lake libraries"})
        check=work/"ReadAll.lean"
        check.write_text("".join("import "+r["module"]+"\n" for r in rows)
                         +"".join("#check "+r["declaration"]+"\n#print axioms "+r["declaration"]+"\n" for r in rows),encoding="utf-8")
        stdout=native(lean,[check.name],work,env)
        for index,row in enumerate(rows):
            name=re.escape(row["declaration"])
            none=re.search("'"+name+"' does not depend on any axioms",stdout)
            positive=re.search("'"+name+r"' depends on axioms:\s*\[([^\]]+)\]",stdout)
            if not none and not positive:
                raise ValueError("Missing axiom audit for "+row["declaration"])
            axioms=set() if none else {a.strip() for a in positive[1].split(",")}
            if axioms!=(set() if index==0 else STANDARD_AXIOMS):
                raise ValueError("Different logical assumptions for "+row["declaration"])
            row["axioms"]=sorted(axioms)
    print(json.dumps({"source_commit":COMMIT,"lean":version,"upstream_revisions":pins,
                      "libraries_on_search_path":len(libs),"empty_project_import_control":"rejected",
                      "compiled_from_git":rows},sort_keys=True,indent=2))


if __name__=="__main__":
    main()
