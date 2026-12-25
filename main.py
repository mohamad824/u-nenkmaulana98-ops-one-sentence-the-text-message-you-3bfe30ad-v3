import os

sentence = "Your mug is still on my counter and I keep moving it around so I don't have to text you, but here I am texting you because I miss you."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(sentence)

if __name__ == "__main__":
    main()
