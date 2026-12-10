import os

RECIPE = """Miso-Caramel Glazed Donuts (makes 12)
Dough: 315g bread flour, 7g instant yeast, 50g sugar, 5g salt, 120ml warm milk (40C), 1 egg, 40g soft butter.
Glaze: 100g sugar, 30g butter, 60ml cream, 15g white miso, pinch flaky salt.
Mix flour, yeast, sugar, salt. Add milk and egg; knead 8 min until smooth. Beat in butter; knead 3 min more. Rise 1 hr until doubled. Roll 1cm thick; cut 12 rings (8cm cutter, 3cm hole). Rise 30 min until puffy. Fry in oil at 175C, 60-75 sec per side, until deep gold. Drain 2 min.
Glaze: melt sugar to amber, 3-4 min, no stirring. Off heat, whisk in butter, then cream slowly (it bubbles), then miso. Cool 2 min; dip warm donuts; rest 10 min to set. Salty-sweet, glossy, gone fast."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
