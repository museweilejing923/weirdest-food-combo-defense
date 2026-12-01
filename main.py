"""Weird food defense: fries in soft serve, argued by texture."""
import os, sys
ENTRY = "Fries in soft serve work because hot, salty crunch melts into cold, sweet cream; the temperature clash wakes your palate, and the fat carries both flavors longer."
MAX_LEN = 199
CLASH_WORDS = ("hot", "cold", "crunch", "cream")
OUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

def not_blank(line):
    return line.strip() != ""

def under_cap(line):
    return len(line) <= MAX_LEN

def single_clean_line(line):
    return "\n" not in line and not any(ord(c) < 32 for c in line)

def closes_with_period(line):
    return line.rstrip().endswith(".")

def hot_cold_clash(line):
    low = line.lower(); return all(w in low for w in CLASH_WORDS)

def flavor_logic(line):
    low = line.lower(); return "palate" in low and "fat carries" in low

def names_combo(line):
    low = line.lower(); return "fries" in low and "soft serve" in low
RULES = [("blank", not_blank), ("over_cap", under_cap), ("messy_chars", single_clean_line), ("no_period", closes_with_period), ("no_clash", hot_cold_clash), ("no_logic", flavor_logic), ("no_combo", names_combo)]

def check_entry(line):
    for rule_name, guard in RULES:
        if not guard(line):
            print(f"rejected: {rule_name}", file=sys.stderr); raise SystemExit(1)

def write_output():
    folder = os.path.dirname(OUT_PATH) or "."
    os.makedirs(folder, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh: fh.write(ENTRY + "\n")

def verify_output():
    with open(OUT_PATH, "rb") as fh: written = fh.read()
    if written != (ENTRY + "\n").encode("utf-8"): print("rejected: bytes_differ", file=sys.stderr); raise SystemExit(1)

def main(): check_entry(ENTRY); write_output(); verify_output()
if __name__ == "__main__": main()
