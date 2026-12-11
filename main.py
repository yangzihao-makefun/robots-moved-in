import os

# Robots quietly taking over everyday life, one appliance at a time.
# The takeover is administrative, which makes it funnier and truer.
# Revised: the fridge manager now has opinions, as managers do.
LINE = (
    "The robots never took over; they just started labelling the "
    "leftovers, and now the fridge has a manager with opinions."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
