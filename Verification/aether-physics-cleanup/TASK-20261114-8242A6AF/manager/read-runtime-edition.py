from pathlib import Path
import json
import sys
from time import monotonic

sys.path.insert(0, str(Path.cwd() / "tools/physics"))
import formal_check
import native_delivery
import run_confined
from source_records import load_json, reference

OLD_RUNTIME = Path("control_records/physics/native-delivery-profiles/delivery-final-native-only-g6-v1.json")


def observe(fn):
    started = monotonic()
    try:
        return {"result": fn(), "elapsed_seconds": monotonic() - started}
    except (OSError, ValueError, TypeError, KeyError) as exc:
        return {"error": str(exc), "exception": type(exc).__name__, "elapsed_seconds": monotonic() - started}


def retained_review():
    manifest = native_delivery._RETAINED_REVIEW_MANIFEST
    binding = load_json(reference(manifest))["owner"]
    return native_delivery.freshness(reference(manifest), binding,
                                     record_path=reference(native_delivery._RETAINED_REVIEW))


def current_tools():
    profile = native_delivery.runtime(native_delivery.ref(OLD_RUNTIME))
    return profile


def transition():
    code, retained, mechanism = formal_check._transition()
    return {"implementation": code, "retained_formal": retained, "mechanism": mechanism}


print(json.dumps({"runner": run_confined.native_ref(run_confined.__file__),
                  "predecessor_runtime": observe(current_tools),
                  "formal_transition": observe(transition),
                  "retained_companion": observe(retained_review)}, indent=2))
