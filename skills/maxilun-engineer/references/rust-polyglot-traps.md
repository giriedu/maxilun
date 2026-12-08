# Polyglot-to-Rust Semantic Traps & Safety Invariants

Behavioral mismatches during Rust ports almost always stem from subtle semantic differences between the source runtime and Rust's standard library. Review the applicable language row before authoring `port.rs` or crate modules.

---

## 1. Cross-Language Traps (All Ports)

1. **Map & Object Key Ordering**: Rust `HashMap` uses randomized iteration order. Whenever serialized JSON, diff output, or iteration order affects callers, use `indexmap::IndexMap` or `BTreeMap` explicitly.
2. **Regex Engine Semantics**: Rust's `regex` crate guarantees linear-time execution and disallows lookaround and backreferences; switch to `fancy-regex` only when lookaround/backreferences are genuinely required. Watch Unicode classes: `\w`, `\d`, `\s`, and `\b` match full Unicode properties by default in Rust, whereas non-`u` JavaScript and default Java regexes are ASCII-only. Disable Unicode mode (`(?-u)` / `unicode(false)`) or spell explicit ASCII classes (`[A-Za-z0-9_]`) when matching ASCII host engines, and test tricky inputs (Turkish dotted `İ`/`ı`, non-ASCII digits, zero-width joiners).
3. **Floating-Point Drift**: Fused multiply-add, libm transcendental implementations, and operation re-association produce ULP differences in physics, geometry, and statistics. Keep exact equality for integers, strings, booleans, and JSON types; apply a relative/absolute float tolerance (e.g., `1e-9`) only with explicit user approval.
4. **Structured Error Parity**: Never panic where the source throws or returns an error. Model internal failures with a dedicated enum (`thiserror`), then convert to the host-expected error type/message strictly at the FFI or CLI boundary.
5. **Memory & Lint Hygiene**:
   - Ban `unsafe` unless required by a C ABI or OS handle; every `unsafe` block must carry an adjacent `// SAFETY:` invariant explaining why undefined behavior is impossible.
   - Ban `.unwrap()`, `.expect()`, `panic!`, `todo!`, and `unimplemented!` on fallible production paths; annotate provably unreachable assertions with `// INFALLIBLE: <reason>`.
   - Prefer `#[expect(clippy::..., reason = "...")]` over `#[allow(...)]` so stale suppressions fail the build automatically once resolved.

---

## 2. Language-Specific Porting Traps (11 Source Runtimes)

| Source Runtime | Key Semantic Differences to Guard Against |
|---|---|
| **TypeScript / JavaScript** | UTF-16 code-unit indexing (`.length`, `.slice`, surrogate pairs) vs Rust UTF-8 byte/char slicing; IEEE-754 `number` (`-0.0`, `NaN`, `Infinity`, integer precision up to `2^53 - 1`); `null` vs `undefined` distinction in JSON/objects; `Array.prototype.sort` default lexicographical string ordering; non-`u` regex ASCII semantics; insertion-ordered object keys (with integer-index keys sorted first). |
| **Python** | Arbitrary-precision `int` overflowing `i64` (use `num-bigint` or explicitly guard bounds); floor division (`//`) and modulo (`%`) on negative numbers vs Rust truncating `/` and `%` (`div_euclid` / `rem_euclid` differ on negative divisors — verify sign rules); `bool` is a subclass of `int` (`True == 1`); dict insertion order preserved (`IndexMap`); `None` vs empty values; truthiness rules. |
| **Go** | Nil slices/maps marshaling (`null` vs `[]`/`{}`); `int` width matching architecture (`isize` vs `i64`); UTF-8 rune iteration replacing invalid sequences with `U+FFFD`; `strings.TrimRight` vs `TrimSuffix`; deferred cleanup ordering and zero-value struct defaults; `strconv` formatting precision. |
| **Ruby** | String mutability and encoding tags (UTF-8 vs ASCII-8BIT/binary); `nil` and `false` as the only falsy values (`0` and `""` are truthy); negative array indexing and inclusive/exclusive ranges (`..` vs `...`); symbol vs string keys in hashes; arbitrary-precision `Integer` promotion. |
| **Java** | Signed fixed-width primitives (`byte` is `i8`, `char` is unsigned UTF-16 `u16`); `String.length()` counts UTF-16 code units; `HashMap` null keys/values; locale-sensitive `toLowerCase()`/`String.format()`; checked vs unchecked exceptions; `BigDecimal` rounding modes in financial code. |
| **Kotlin** | Null-safe chaining (`?.`, `?:`) vs Rust `Option`; JVM integer overflow wrapping silently (Rust panics in debug / wraps in release — use explicit `wrapping_*` or `checked_*`); Kotlin `Regex` backed by JVM `java.util.regex` (ASCII default `\w`); data-class structural equality on collections. |
| **C** | Undefined behavior on signed overflow vs two's-complement assumptions; NUL-terminated byte strings (`CStr`/`CString`) vs arbitrary non-UTF-8 byte buffers (`&[u8]`); `char` signedness varying by platform; `errno` propagation; explicit alignment/padding in `#[repr(C)]` structs. |
| **PHP** | Loose type juggling (`"123abc" == 123`, `empty("0") === true`); unified ordered array serving as both list and associative map (`IndexMap` + integer string key coercion); byte-based `strlen`/`substr` vs multibyte `mb_*`; `null` coalescing and silent undefined-key notices. |
| **C# (.NET)** | UTF-16 `string`/`char`; `decimal` (128-bit base-10, use `rust_decimal` — never `f64` for money); `CultureInfo` formatting/case comparison (`Ordinal` vs `CurrentCulture`); banker's rounding (`MidpointRounding.ToEven`) as `Math.Round` default; `DateTimeKind` (UTC vs Local vs Unspecified). |
| **PowerShell** | Case-insensitive string operators (`-eq`, `-like`, `-match`) by default vs `-ceq`; pipeline unrolling of single-element arrays into scalars; `$null` propagation in comparisons; Windows CRLF line endings and UTF-16/UTF-8 BOM handling in text streams. |
| **Swift** | Extended grapheme cluster indexing (`String.count` counts visual characters, not UTF-8 bytes or Unicode scalar values — use `unicode-segmentation`); trapping integer overflow by default (use `checked_*`); copy-on-write value semantics for `Array`/`Dictionary`; `NSRegularExpression` ICU regex syntax. |

