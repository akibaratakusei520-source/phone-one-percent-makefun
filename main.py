"""Phone at 1%: the funniest excuse, delivered before it dies."""
import os

LINE = (  # under the 140-char cap"My phone is at 1%, which is exactly the battery it needs to send "
        "one dramatic goodbye text and then become a very expensive coaster.")

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
