import os
import cv2
import numpy as np
import easyocr
from PIL import ImageGrab

reader = easyocr.Reader(['en'], gpu=False)

COORDS_FILE = ".board_coords.npy"
DEBUG_DIR = "debug"

def _capture_screen():
    screenshot = ImageGrab.grab()
    return cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

def _select_grid(img):
    print("draw a rectangle around the 4x4 letter grid, then press ENTER.")
    while True:
        roi = cv2.selectROI("Select Grid", img, fromCenter=False)
        cv2.destroyAllWindows()
        x, y, w, h = roi
        if w > 0 and h > 0:
            return roi
        print("no region selected.")

def _extract_letter(cell, debug_path=None):
    # Crop out the tile border (keep center 70%)
    h, w = cell.shape[:2]
    my, mx = int(h * 0.15), int(w * 0.15)
    cell = cell[my:h-my, mx:w-mx]

    gray = cv2.cvtColor(cell, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    dilated = cv2.dilate(thresh, kernel, iterations=1)
    padded = cv2.copyMakeBorder(dilated, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value=0)
    if debug_path:
        cv2.imwrite(debug_path, padded)
    result = reader.readtext(padded, allowlist='1ABCDEFGHIJKLMNOPQRSTUVWXYZ', detail=0)
    letter = result[0] if result else ''
    ch = letter[0] if letter else 'i'
    return 'i' if ch == '1' else ch.lower()

def _extract_all(img, roi, debug=False):
    x, y, w, h = [int(v) for v in roi]
    grid = img[y:y+h, x:x+w]
    cell_h, cell_w = h // 4, w // 4

    if debug:
        os.makedirs(DEBUG_DIR, exist_ok=True)
        cv2.imwrite(f"{DEBUG_DIR}/grid.png", grid)

    letters = []
    for r in range(4):
        for c in range(4):
            cell = grid[r*cell_h:(r+1)*cell_h, c*cell_w:(c+1)*cell_w]
            debug_path = f"{DEBUG_DIR}/cell_{r}{c}.png" if debug else None
            letter = _extract_letter(cell, debug_path=debug_path)
            if debug:
                print(f"  cell ({r},{c}): '{letter}'")
            letters.append(letter)

    return "".join(letters)

def get_board(recalibrate=False, debug=False):
    img = _capture_screen()
    if debug:
        os.makedirs(DEBUG_DIR, exist_ok=True)
        cv2.imwrite(f"{DEBUG_DIR}/screenshot.png", img)

    try:
        if recalibrate:
            raise FileNotFoundError
        roi = np.load(COORDS_FILE)
    except FileNotFoundError:
        roi = _select_grid(img)
        np.save(COORDS_FILE, roi)

    letters = _extract_all(img, roi, debug=debug)
    if "?" in letters:
        print(f"WARN: OCR missed some letters: {letters}")
    return letters
