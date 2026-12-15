"""Write the reusable same-face AI image formula to /output/entry.txt."""
import os
import sys

ENTRY = """Paste FACE+LIGHT verbatim, same seed/ref; edit {slots} only.
FACE Mara Venn,34F: long oval, high cheekbones, narrow jaw; deep amber eyes 1 eye-width apart, low straight brows; long narrow-bridge nose; small mouth, fuller lower lip; warm-olive skin, pores, nose freckles, mole under left eye; centre-part black jaw bob, straight hairline, no fringe.
STYLE+LIGHT: editorial photo 85mm f/2.8, fine grain; only teal #14424A/amber #C98A3D/bone #E8DCC8; soft 5200K key 45°L, amber rim R, low contrast.
TEMPLATE [FACE]+[LIGHT]{pose=¾-turn}{wardrobe=bone knit}{camera=waist-up,eye-level}{scene=teal wall}. Swap FACE=new character.
SCENES (mole/bob/amber eyes/L-key hold): 1 knit/teal studio. 2 amber raincoat+umbrella, wet street, full-length. 3 teal dress, library window, seated.
NEG: lookalike, eye/mole change, fringe, filtered/plastic skin, neon, extra fingers.
CHECK NO=reroll: mole/amber 1-width eyes/bob unchanged? L-key 5200K? palette held? 5 fingers/grain? Drift: FACE first, raise ref weight."""


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
