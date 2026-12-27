#!/bin/bash
# EP87 original score: layered sine drones in A (98/146.83/196/293.66 Hz),
# brown-noise texture, tremolo, echo, compression. No library track.
# Output normalised to about -19 dB mean / -9 dB peak before the mix duck.
export PATH=/home/user/ur_studio/bin:$PATH
cd /home/user/.cache/ep87/music
ffmpeg -v error -y \
 -f lavfi -i "sine=frequency=98:duration=700" \
 -f lavfi -i "sine=frequency=146.83:duration=700" \
 -f lavfi -i "sine=frequency=196:duration=700" \
 -f lavfi -i "sine=frequency=293.66:duration=700" \
 -f lavfi -i "anoisesrc=color=brown:duration=700:amplitude=0.28" \
 -filter_complex "[0]volume=0.34,tremolo=f=0.13:d=0.55[a];[1]volume=0.24,tremolo=f=0.11:d=0.5[b];[2]volume=0.18,tremolo=f=0.17:d=0.45[c];[3]volume=0.09,tremolo=f=0.21:d=0.4[d];[4]lowpass=f=1200,highpass=f=60,volume=0.16[e];[a][b][c][d][e]amix=inputs=5:duration=longest,aecho=0.8:0.72:420|780:0.28|0.18,acompressor=threshold=0.07:ratio=3.2:attack=25:release=320,afade=t=in:st=0:d=6,afade=t=out:st=688:d=12[out]" \
 -map "[out]" -ar 48000 -ac 2 -b:a 160k bed_raw.mp3
# two gain stages: the graph output is quiet, so lift it, limit, then trim
ffmpeg -v error -y -i bed_raw.mp3 -af "volume=13.5,alimiter=limit=0.62" -b:a 160k bed2.mp3
ffmpeg -v error -y -i bed2.mp3 -af "volume=0.40" -b:a 160k bed.mp3
ffmpeg -hide_banner -i bed.mp3 -af volumedetect -f null /dev/null 2>&1 | grep -E "mean_volume|max_volume"
