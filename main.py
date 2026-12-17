import os

ENTRY = """Toasted Rice, Vanilla Bean and Cracked Coffee (room scent only)

Need: 120g jasmine rice; 30g whole medium-roast coffee beans; 1 vanilla pod (3g), split, scraped; 12g light brown sugar; 1g sea salt; 2 orange-peel strips, 5x1cm, pith removed.

1. Toast rice in a dry pan, medium heat, 6-8 minutes, stirring, till pale gold and nutty. Cool 15 minutes.
2. Crack beans into quarters, not powder. Rub vanilla seeds into sugar and salt.
3. Layer all in a clean 500ml jar. Rest sealed 24 hours; then open 2-3 hours daily, shaking each morning. Replace peel after 7 days; remake after 3 weeks.

Scent: warm toasted grain, rounded coffee softened by creamy vanilla, orange lifting the finish, like a bakery doorway beside a cafe. Rice stops coffee turning bitter. Do not eat, apply to skin, or heat.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
