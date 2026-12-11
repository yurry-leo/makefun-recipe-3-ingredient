"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""

LINE = (
    "500g floury potatoes, 125g cold salted butter, 100ml hot milk: rice "
    "steaming-hot, beat butter in cube by cube, whisk milk to glossy ribbons, "
    "sieve for silk."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
