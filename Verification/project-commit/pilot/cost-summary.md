# Commit review pilot cost

The knowledge-curator completed three separate source reviews during one observed native assignment turn. Its elapsed time from release check to the completed candidate was 316.35 seconds. Lower-level model calls and token counts were unavailable. No build, note, publication or Git write ran in the live project.

| Case | Changed paths | First Git read bytes | First Git read seconds | Suggested wiki builds after owner checks |
| --- | ---: | ---: | ---: | ---: |
| shared-shear-cone | 617 | 1170076 | 0.5681224159779958 | 1 |
| editorial | 1 | 21386 | 0.1343635840457864 | 0 |
| generator-only | 1 | 510024 | 0.1773001659894362 | 1 |

The Git read intervals overlap and exclude later lookups and inference. A current editorial-only case avoids one wiki build compared with always building. The shear case depends on admitted evidence and completed publication. The generator fixture demonstrated a changed input fingerprint, with its actual rebuild still to qualify.
