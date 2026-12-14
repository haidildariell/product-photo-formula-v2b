import os

ENTRY = (
    "FORMULA: Studio e-commerce photo, [product+material+label], "
    "[scale prop], on [surface], [background+palette], "
    "[key light direction+softbox], [fill ratio], [shadow], [angle], "
    "[lens+f-stop], [crop], [style], [gloss/reflection control]. "
    "Negative: no hands, extra text, watermark, warped logo.\n"
    "EXAMPLE: Studio e-commerce photo, 200g matte black soy candle tin, "
    "kraft label \"CEDAR EMBER\" in white sans, brass wick trimmer and "
    "cedar sprig for scale, on dark walnut board, charcoal background, "
    "rust-gold palette, 45-degree strip softbox from right, black flag "
    "fill 3:1, soft contact shadow, low three-quarter angle, 90mm f/11, "
    "centered square crop, minimalist style, satin gloss on tin rim, "
    "trimmed soot-free wick. Negative: no hands, extra text, watermark, "
    "warped logo.\n"
)


def write_best_effort(path):
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    write_best_effort(os.path.join(out_dir, "entry.txt"))
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    write_best_effort(local)


if __name__ == "__main__":
    main()
