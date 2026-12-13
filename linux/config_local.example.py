# Settings for the slow Linux PC. Copy to the project folder:  cp linux/config_local.example.py config_local.py
# Only put here what differs from config.py; everything else comes from config.py.
FPS = 12
MODEL = "qwen2.5:0.5b"
NUM_CTX = 1024
MAX_TOKENS = 100
HISTORY_TURNS = 2
WEB_RESULTS = 2
FETCH_PAGES = False
ARDUINO_PORT = None        # find the board automatically (or e.g. "/dev/ttyUSB0")
