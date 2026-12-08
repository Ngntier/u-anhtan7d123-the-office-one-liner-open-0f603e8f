import os


# Output contract: writes one 105-char office joke to $MAKEFUN_OUTPUT_DIR/entry.txt
def main():
    joke = "The office thermostat is controlled by one guy named Dave. Dave left in 2021. We haven't been warm since."
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(joke)


if __name__ == "__main__":
    main()
