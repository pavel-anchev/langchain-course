import os

from dotenv import load_dotenv

load_dotenv()

def main():
    key = os.getenv("MISTRAL_API_KEY")
    print(f"My key is {key}")


if __name__ == "__main__":
    main()
