import time
import Quartz
import pyautogui
from PIL import ImageGrab

WORD_DELAY = 0.1
DRAG_STEP_DURATION = 0.05

def _scale_factor():
    screenshot = ImageGrab.grab()
    logical_w, _ = pyautogui.size()
    return screenshot.width / logical_w

def _cell_center(r, c, roi, scale):
    x, y, w, h = [int(v) for v in roi]
    cell_w, cell_h = w // 4, h // 4
    px = (x + int((c + 0.5) * cell_w)) / scale
    py = (y + int((r + 0.5) * cell_h)) / scale
    return (px, py)

def _drag_to(x, y):
    # pyautogui.moveTo sends MouseMoved events; macOS needs LeftMouseDragged during a drag
    event = Quartz.CGEventCreateMouseEvent(
        None,
        Quartz.kCGEventLeftMouseDragged,
        (x, y),
        Quartz.kCGMouseButtonLeft
    )
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, event)
    time.sleep(DRAG_STEP_DURATION)

def play_word(path, roi, scale):
    points = [_cell_center(r, c, roi, scale) for r, c in path]
    pyautogui.mouseDown(*points[0])
    time.sleep(0.1)
    for px, py in points[1:]:
        _drag_to(px, py)
    pyautogui.mouseUp()
    time.sleep(WORD_DELAY)

def play_all(words_and_paths, roi):
    scale = _scale_factor()
    print(f"Display scale: {scale}x")
    print("starting in 2 seconds. switch to mirroring tab")
    time.sleep(1)
    try:
        for word, path in words_and_paths:
            print(f"Playing: {word}")
            play_word(path, roi, scale)
    except KeyboardInterrupt:
        pyautogui.mouseUp()
        print("\nStopped.")
