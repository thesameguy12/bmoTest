@echo off
rem Streams this laptop's microphone to the BMO PC over SSH (temporary, until BMO has his own mic).
rem Needs: ffmpeg (winget install ffmpeg) and SSH access to the BMO PC.
rem On the BMO PC, run linux/laptop-mic.sh first. Close this window to stop streaming.

rem ---- edit these two lines ----
set BMO=bemo@100.126.16.98
rem  ^ the BMO PC's address: run  hostname -I  on it
rem Laptop mic "Microphone Array (Intel Smart Sound Technology for Digital Microphones)", by its
rem "Alternative name" (the normal name has a (R) sign that .bat files mangle).
rem To list mics:  ffmpeg -hide_banner -list_devices true -f dshow -i dummy
set MIC=@device_cm_{33D9A762-90C8-11D0-BD43-00A0C911CE86}\wave_{77A356F5-2C61-4B00-919C-D871C74D75F1}

echo Streaming "%MIC%" to %BMO% ... (close this window to stop)
ffmpeg -hide_banner -loglevel error -f dshow -audio_buffer_size 30 -i audio="%MIC%" ^
  -ac 1 -ar 16000 -f s16le - | ssh %BMO% "pacat --playback --device=laptop_mic --format=s16le --rate=16000 --channels=1 --latency-msec=60 --raw"
pause
