#!/usr/bin/env python3
"""Deterministically write the Coco-inspired DIY perfume recipe entry."""
import os

TEXT = """LYCHEE OVER SICILY (own Coco Mademoiselle-inspired blend, not original): 15ml 20% EDP, ~$7.
Amber 15ml bottle, pipette, 12ml perfumer's alcohol/190-proof vodka, cosmetic oils (lychee/musk/vanilla fragrance; rest essential).
60 drops=3ml: BASE patchouli 9, white musk 8, vanilla 4, vetiver 3; HEART May rose 10, jasmine 6, lychee 5; TOP Sicilian orange 8, bergamot FCF 7.
Base>heart>top, add alcohol, shake 30s. Rest dark/cool 21d: shake daily x3, then weekly. Chill 24h, coffee-filter (opt.).
0-15m orange-bergamot sparkle; 30m rose-jasmine+juicy lychee; 4h+ patchouli-vetiver, vanilla, musk.
Sharp: +2 musk, 1 vanilla, rest 3d. Sweet: +2 bergamot, 1 vetiver. Subs: lychee>pear, musk>ambrette oil.
Safety: FCF=no sun rash; patch-test 24h; supplier limits; no broken skin/eyes; flammable; kids away.
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
