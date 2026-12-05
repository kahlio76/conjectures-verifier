# Emit KernelBench.lean: Erdős–Turán Sidon sets {2pk + (k^2 mod p)} packed into Nat literals,
# checked by `decide +kernel` with a bitmask-of-sums checker.
import sys
def et(p): return [2*p*k + (k*k) % p for k in range(p)]
def pack(xs, w): 
    v = 0
    for i, x in enumerate(xs): v |= x << (i*w)
    return v
lines = ["import Mathlib", "", "namespace KitBench", "",
"/-- read the i-th w-bit field of a packed Nat (GMP-accelerated shifts/mod in the kernel) -/",
"def field (data w i : Nat) : Nat := (data >>> (i * w)) % (2 ^ w)", "",
"/-- unpack `n` fields -/",
"def unpack (data w : Nat) : Nat → List Nat",
"  | 0 => []",
"  | n + 1 => unpack data w n ++ [field data w n]", "",
"/-- all pairwise sums a+b (a ≤ b by position) distinct, tracked in a bitmask Nat -/",
"def sidonAux (seen : Nat) (prev : List Nat) : List Nat → Bool",
"  | [] => true",
"  | a :: rest =>",
"    let sums := (a :: prev).map (· + a)",
"    match sums.foldl (fun (acc : Option Nat) s => acc.bind fun m =>",
"        if m.testBit s then none else some (m ||| (1 <<< s))) (some seen) with",
"    | none => false",
"    | some seen' => sidonAux seen' (a :: prev) rest", "",
"def sidonCheck (xs : List Nat) : Bool := sidonAux 0 [] xs", ""]
for p in map(int, sys.argv[1:]):
    xs = et(p); w = max(xs).bit_length()
    lines.append(f"def data{p} : Nat := {hex(pack(xs, w))}")
    lines.append(f"set_option maxRecDepth 100000 in")
    lines.append(f"theorem sidon{p} : sidonCheck (unpack data{p} {w} {p}) = true := by decide +kernel")
    lines.append("")
lines.append("end KitBench")
open("KernelBench.lean", "w").write("\n".join(lines) + "\n")
