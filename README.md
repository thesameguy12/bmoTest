# BMO - setup

1. Python 3.10+  ->  `pip install -r requirements.txt`
2. Ollama: https://ollama.com  ->  `ollama pull qwen2.5:1.5b`
3. espeak-ng (voice): Windows = installer from github.com/espeak-ng/espeak-ng/releases,
   Debian = `sudo apt install espeak-ng libportaudio2`
4. `python main.py`  (first run downloads the speech model, so it needs internet)

## Talking
Say "hey BMO" (then pause and ask, or say it all in one go). BMO is deaf while he
thinks/talks. Voice commands that never touch the LLM: "volume up/down", "volume 40",
"mute", "play <song>", "stop the music", "pause", "play snake", "play tic tac toe", "games".

## Buttons (the Arduino just types these keys - change them in config.BUTTONS)
| button   | key   | on the face screen           | in a game              |
|----------|-------|------------------------------|------------------------|
| d-pad    | arrows| up/down = volume             | move                   |
| green    | left click | open games menu              | confirm / play again   |
| red      | right click | stop music                   | back to menu           |
| triangle | Enter | open the text bar to type     | pause (Snake)          |
Double tap the screen = text bar too, ESC = quit.

## Arduino buttons
Plug the board in and start BMO: he reads lines like `up`, `down`, `left`, `right`,
`green`, `red`, `triangle` over USB serial (115200 baud). Sketch: `hardware/buttons.ino`.
Debian: `sudo usermod -aG dialout $USER`, then log out and in once.

## Music
Drop mp3/ogg/wav files into `music/` ("play <part of the filename>").
For online free (Creative Commons) music: free key at developer.jamendo.com ->
JAMENDO_CLIENT_ID in config.py.

## Volume
The volume buttons/commands change the real computer volume (config.SYSTEM_VOLUME).
Windows: `pip install pycaw` (already in requirements). Debian: needs `pactl`, `wpctl` or `amixer`
(`sudo apt install alsa-utils` if none is installed).

## Idle clock / subtitles
IDLE_CLOCK, IDLE_CLOCK_AFTER, SUBTITLES in config.py.

## Settings for one computer only
Put settings that differ on one machine in `config_local.py` (not in git, `git pull` never
touches it); they override config.py. The slow Linux PC: `cp linux/config_local.example.py config_local.py`.

## Linux: start BMO automatically
`linux/install-autostart.sh` (undo: `linux/install-autostart.sh off`). For no password at boot,
turn on automatic login: `sudo nano /etc/lightdm/lightdm.conf`, under `[Seat:*]` set
`autologin-user=<you>`. (First start after new images is slower: BMO saves screen-sized copies
in assets/.cache/.)

## Mic test
`venv/bin/python linux/mic_test.py` shows the mic level for 15 s and says if BMO can hear it.

## Linux: hotkey to turn BMO on/off (Ollama keeps running)
`linux/bmo-toggle.sh` starts BMO, or closes him if he's running. Ollama runs as its own service
and keeps the model in memory (config.OLLAMA_KEEP_ALIVE = -1), so answers are fast right after
turning him back on.
2. Xfce: Settings -> Keyboard -> Application Shortcuts -> + Add, command
   `/home/<you>/bmo/linux/bmo-toggle.sh`, then press your key or combo (e.g. Super+B).
   GNOME: Settings -> Keyboard -> Custom Shortcuts. KDE: System Settings -> Shortcuts -> Add New -> Command.
3. Log: `$XDG_RUNTIME_DIR/bmo.log` (usually /run/user/1000/bmo.log).

## Temporary: use the laptop's microphone over SSH
1. BMO PC: `sudo apt install openssh-server pulseaudio-utils`, then run `linux/laptop-mic.sh`
   after each login (creates a virtual mic "Laptop_mic" and makes it the default).
   `linux/laptop-mic.sh off` switches back to the normal mic.
2. Laptop (Windows): `winget install ffmpeg`, set BMO= and MIC= in `windows/laptop-mic.bat`,
   double-click it. Close the window to stop streaming.
3. Start BMO with the hotkey as usual.
