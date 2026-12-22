# Per My Last Refill: Empty Mug Resigns at 3 PM
# Writes one text from an empty desk mug negotiating for an afternoon refill.
import os
import shutil

ENTRY = "Per my last refill at 9:12: it's 3 PM, I'm dry, ring-stained, and watching you hydrate the plant. Coffee by 3:10 or I resign to the paperclip drawer."


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
