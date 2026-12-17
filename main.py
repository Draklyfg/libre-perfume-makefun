import os

ENTRY = """Libre-Inspired Perfume (30g bottle, original blend)
Base: 0.6g white musk, 0.4g vanilla absolute, 0.5g cedarwood oil, 0.3g ambergris accord.
Heart: 1.4g lavender oil, 0.7g orange blossom absolute, 0.5g jasmine absolute.
Top: 0.8g mandarin oil, 0.5g petitgrain oil, 0.2g blackcurrant bud absolute.
Plus 24g perfumer's alcohol.
Weigh base, heart, then top into a glass bottle on a 0.01g scale — heavy notes first, so the bright top cannot evaporate. Add alcohol, cap, shake 30 seconds until clear.
Macerate 14 days in a dark cupboard, shaking daily; rest 48 hours chilled, then decant to a spray bottle. Lavender leads; citrus sparkles over white flowers; vanilla-musk dries down warm.
Safety: patch-test one spray inside your elbow for 24 hours; stop if it itches. Keep from eyes and flame."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
