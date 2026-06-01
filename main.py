import argparse
import numpy as np
from WordHuntBoard import WordHuntBoard
from BoardExtractor import get_board, COORDS_FILE
from AutoPlayer import play_all

def main():
    parser = argparse.ArgumentParser(description="Word Hunt solver and auto-player")
    parser.add_argument("--play", action="store_true")
    parser.add_argument("--manual", action="store_true")
    parser.add_argument("--recalibrate", action="store_true")
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()

    if args.manual:
        letters = input("Enter board: ").strip().lower()
    else:
        print("Capturing board from screen...")
        letters = get_board(recalibrate=args.recalibrate, debug=args.debug)
        print(f"Detected: {letters}")

    whb = WordHuntBoard(letters)
    words_and_paths = whb.solve()

    print(f"\nFound {len(words_and_paths)} words:")
    for word, _ in words_and_paths:
        print(word)

    if args.play:
        roi = np.load(COORDS_FILE)
        play_all(words_and_paths, roi)

if __name__ == "__main__":
    main()
