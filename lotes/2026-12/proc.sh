#!/bin/bash
# uso: proc.sh CARPETA URL  -> voz, spec, preview y render
d=$1; u=$2; cd /home/claude/lote/$d || exit 1
[ -s raw.mp3 ] || curl -sSL -o raw.mp3 "$u" || exit 2
ffmpeg -nostdin -y -loglevel error -i raw.mp3 -af "silenceremove=start_periods=1:start_threshold=-45dB" voz.mp3 || exit 3
python3 /home/claude/datazo-diario/batch.py plan.json voz.mp3 spec.json </dev/null >/dev/null || exit 4
python3 -c "import json;s=json.load(open('spec.json'));s['voice']='voz.mp3';s['scenes'][0]['cover_until']=s['scenes'][0]['dur'];json.dump(s,open('spec.json','w'),ensure_ascii=False,indent=1)"
python3 /home/claude/datazo-diario/engine.py spec.json prev.png --preview 0,5 </dev/null >/dev/null 2>&1
python3 /home/claude/datazo-diario/engine.py spec.json video.mp4 </dev/null >log.txt 2>&1 || exit 5
cp video.mp4 /home/claude/lote/up/datazo_${d#*_}.mp4
echo "$d OK $(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4) $(stat -c%s video.mp4)"
