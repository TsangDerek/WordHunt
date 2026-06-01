import sys
import numpy as np
from WordHuntBoard import WordHuntBoard
from BoardExtractor import get_board, COORDS_FILE
from AutoPlayer import play_all

def main():
    recalibrate = "--recalibrate" in sys.argv
    debug = "--debug" in sys.argv
    autoplay = "--play" in sys.argv

    if "--manual" in sys.argv:
        letters = input("Enter board: ").strip().lower()
    else:
        print("Capturing board from screen...")
        letters = get_board(recalibrate=recalibrate, debug=debug)
        print(f"Detected: {letters}")

    whb = WordHuntBoard(letters)
    words_and_paths = whb.solve()

    print(f"\nFound {len(words_and_paths)} words:")
    for word, _ in words_and_paths:
        print(word)

    if autoplay:
        roi = np.load(COORDS_FILE)
        play_all(words_and_paths, roi)

if __name__ == "__main__":
    main()
