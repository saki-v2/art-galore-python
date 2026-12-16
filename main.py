#runs the cli
from gallery import Gallery
from cli import run


def main():
    gallery = Gallery()
    try:
        run(gallery)
    except KeyboardInterrupt:
        print("\nGoodbye!")


if __name__ == "__main__":
    main()