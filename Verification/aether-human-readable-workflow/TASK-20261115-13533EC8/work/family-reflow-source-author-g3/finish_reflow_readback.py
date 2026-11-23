"""Reopen the exact staged source graph with the scoped retained-span disposition."""

from pathlib import Path

import reflow_successors as source

HOLD = {
    "path": f"{source.WORKER}/retained-span-scope-hold.json",
    "sha256": "681c3388ecf9cdd87d331312b7b3b2c99fe0960fbb6c82cdab4193b02daf08bd",
}
require = source.require


class ScopedReflow(source.Reflow):
    def __init__(self, own):
        super().__init__(own)
        hold = self.load(HOLD)
        require(hold["assignment"] == source.ASSIGNMENT and hold["exact_basis"] == self.operand_ref,
                "same_retained_span_input_scope")
        leaf, = hold["exact_retained_leaves"]
        require(leaf["all_span_objects_exact_unchanged"] and len(leaf["units"]) == 2,
                "exact_retained_span_footprint")
        self.retained_leaf = leaf["ref"]
        self.retained_units = {(item["work"], item["unit"], item["start_line"], item["end_line"],
                                item["span_sha256"]) for item in leaf["units"]}

    def unit_audit(self, old, new):
        previous = self.load(old["coverage"])
        current = self.load(new["coverage"])
        require(previous["total_dispositions"] == current["total_dispositions"], "same_unit_dispositions")
        unit_ids, retained = [], set()
        direct_read_count = 0
        for before_ref, after_ref in zip(previous["exact_unit_shards"], current["exact_unit_shards"], strict=True):
            before, after = self.load(before_ref), self.load(after_ref)
            for left, right in zip(before["rows"], after["rows"], strict=True):
                require(all(left.get(key) == right.get(key) for key in
                            ("unit_id", "before", "disposition", "kind", "citations", "label_tokens")),
                        f"exact_source_unit:{left['unit_id']}")
                unit_ids.append(left["unit_id"])
                for old_span, span in zip(left["after"], right["after"], strict=True):
                    source_ref = span["source"]
                    first, last = span["start_line"], span["end_line"]
                    checksum = span["span_sha256"]
                    if any(Path(source_ref["path"]).is_relative_to(grant) for grant in self.reads):
                        lines = self.open_ref(source_ref).splitlines(keepends=True)
                        require(1 <= first <= last <= len(lines)
                                and source.digest(b"".join(lines[first - 1:last])) == checksum,
                                f"current_exact_unit_span:{right['unit_id']}")
                        direct_read_count += 1
                        continue
                    key = (old["position"], right["unit_id"], first, last, checksum)
                    require(span == old_span and source_ref == self.retained_leaf and key in self.retained_units,
                            f"unselected_retained_operand:{source_ref['path']}")
                    require(key not in retained, f"reused_retained_operand:{key}")
                    retained.add(key)
        require(len(unit_ids) == sum(previous["total_dispositions"].values()), "complete_unit_coverage")
        require(retained == {item for item in self.retained_units if item[0] == old["position"]},
                "complete_exact_retained_locator_coverage")
        return {"count": len(unit_ids), "distinct_ids": len(set(unit_ids)),
                "ordered_unit_ids_sha256": source.digest(source.encode(unit_ids)),
                "before": old["coverage"], "after": new["coverage"],
                "current_granted_spans_reopened": direct_read_count,
                "retained_unchanged_locator_count": len(retained),
                "retained_locator_evidence": HOLD if retained else None}


if __name__ == "__main__":
    source.Reflow = ScopedReflow
    source.main()
