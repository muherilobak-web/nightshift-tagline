# Nightshift Tagline Contest - entry program.
# Writes the chosen tagline to the absolute output path /output/entry.txt,
# or to the path in ENTRY_OUTPUT when that variable is set.
# Deterministic: no network, no file reads at runtime, no secrets.

import os

TAGLINE = "Nightshift counts every payment in the x402 agent economy, on-chain, and publishes corrections."

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def main():
    output_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT_PATH
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(TAGLINE.encode("utf-8"))
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
