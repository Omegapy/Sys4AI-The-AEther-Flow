import Init
def main (args : List String) : IO Unit := do
  let h ← IO.FS.Handle.mk args[0]! IO.FS.Mode.write
  let chunk := ByteArray.mk (Array.replicate 1048576 (120 : UInt8))
  for _ in List.range 257 do
    h.write chunk
