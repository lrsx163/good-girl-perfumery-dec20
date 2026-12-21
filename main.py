import os

# Gate: /output/entry.txt must be 1-1000 characters; ENTRY is 992.
ENTRY = """Good Girl, Inspired — 30 g kitchen perfume (not affiliated)
Tuberose/jasmine sambac lead; coffee/cacao warm centre; almond, tonka bean, vanilla sweeten base.
Use perfumery fragrance oils/absolutes only, never bitter-almond essential oil. Obey each supplier's skin maximum; if lower, reduce that note, add alcohol to weight.
Weigh: perfumer's alcohol 24.0 g; almond 0.6 g; coffee 0.9 g; tuberose 1.2 g; jasmine sambac 1.0 g; tonka bean 0.9 g; cacao 0.6 g; vanilla 0.8 g. Total 30.0 g (20% scent).
1) In a glass bottle on a 0.01 g scale add tonka, vanilla, cacao, almond; swirl. 2) Add tuberose, jasmine sambac, then coffee. 3) Add alcohol, cap, shake 30 seconds. Label name/date. Flammable: no flame/heat.
Macerate sealed, cool/dark, 4 weeks: shake daily in week 1, then weekly. Rest 2 days; smell on a paper strip. If sharp, cure 2 more weeks.
Patch test: 1 drop on inner elbow, wait 24 hours. Do not use if red, itchy or burning; avoid eyes, broken skin, children. Stop if irritation occurs."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
