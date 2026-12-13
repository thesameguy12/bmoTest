@echo off
rem Streams this laptop's microphone to the BMO PC over SSH (temporary, until BMO has his own mic).
rem Needs: ffmpeg (winget install ffmpeg) and SSH access to the BMO PC.
rem On the BMO PC, run linux/laptop-mic.sh first. Close this window to stop streaming.

rem ---- edit these two lines ----
set BMO=bemo@192.168.1.50
rem  ^ the BMO PC's address: run  hostname -I  on it
set MIC=Microphone Array (Realtek(R) Audio)
rem To see your mic's exact name:  ffmpeg -hide_banner -list_devices true -f dshow -i dummy

echo Streaming "%MIC%" to %BMO% ... (close this window to stop)
ffmpeg -hide_banner -loglevel error -f dshow -audio_buffer_size 30 -i audio="%MIC%" ^
  -ac 1 -ar 16000 -f s16le - | ssh %BMO% "pacat --playback --device=laptop_mic --format=s16le --rate=16000 --channels=1 --latency-msec=60 --raw"
pause
