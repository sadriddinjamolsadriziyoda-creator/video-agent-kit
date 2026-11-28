#!/usr/bin/env bash
# RAOS reel "Qaytib kelmagan mijoz" — stock (Pexels) + TTS + SFX -> 1080x1920 30fps
set -euo pipefail
cd "$(dirname "$0")/.."
VOICE_DIR="voice/${VOICE:-uz-UZ-SardorNeural}"
OUT="${OUT:-out/raos-navbat-v1.mp4}"
mkdir -p work/seg work/cap work/fonts out
cp -f /c/Windows/Fonts/seguibl.ttf /c/Windows/Fonts/segoeuib.ttf /c/Windows/Fonts/segoeui.ttf work/fonts/

COOL="eq=saturation=0.55:contrast=1.06:brightness=-0.03,colorbalance=rs=-0.04:gs=-0.01:bs=0.07:rm=-0.03:bm=0.05,vignette=PI/5"
WARM="eq=saturation=1.12:contrast=1.05:brightness=0.01,colorbalance=rs=0.05:gs=0.01:bs=-0.05:rm=0.03:bm=-0.03"

# name src ss dur cropW cropX grade zoomMax reverse
seg() {
  local name=$1 src=$2 ss=$3 dur=$4 cw=$5 cx=$6 grade=$7 zmax=$8 rev=$9
  local g; [ "$grade" = cool ] && g=$COOL || g=$WARM
  local frames; frames=$(python -c "print(round($dur*30))")
  local f="crop=${cw}:ih:${cx}:0,scale=1080:1920:flags=lanczos,setsar=1,fps=30"
  [ "$rev" = 1 ] && f="$f,reverse"
  if [ "$zmax" != 1 ]; then
    f="$f,scale=2160:3840:flags=lanczos,zoompan=z='1+(${zmax}-1)*on/${frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"
  fi
  f="$f,$g,format=yuv420p"
  ffmpeg -v error -y -ss "$ss" -t "$dur" -i "stock/$src.mp4" -an -vf "$f" -frames:v "$frames" \
    -c:v libx264 -preset medium -crf 16 -r 30 "work/seg/$name.mp4"
  echo "seg $name ok ($frames f)"
}

seg A  8421349  0.3 2.6 810 745  cool 1    1
seg B  8421362  3.8 2.0 810 1131 cool 1.06 0
seg C1 5466766  1.0 1.4 607 426  cool 1    0
seg C2 8421347  0.2 1.3 810 107  cool 1.05 0
seg D  8421362  7.5 3.1 810 1750 cool 1.12 0
seg E1 29832466 0.0 1.5 810 195  warm 1    0
seg E2 8421360  1.0 1.9 810 747  warm 1    0
seg F1 8421353  4.5 1.6 810 747  warm 1    0
seg F2 8421346  0.2 1.8 810 700  warm 1.04 0
seg G  8421643  0.0 6.8 810 568  warm 1.08 0

: > work/seg/list.txt
for n in A B C1 C2 D E1 E2 F1 F2 G; do echo "file '$n.mp4'" >> work/seg/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i work/seg/list.txt -c copy work/base.mp4
echo "base: $(ffprobe -v error -show_entries format=duration -of csv=p=0 work/base.mp4)s"

# ---------- captions (UTF-8 textfiles) ----------
cap() { printf '%s' "$2" > "work/cap/$1.txt"; }
cap c1 $'Bu mijoz endi\nqaytib kelmaydi'
cap c2 $'Sababi —\nkassadagi navbat'
cap c3 $'Kalkulyator.\nDaftar.'
cap c4 $'Narxni eslash...'
cap c5 $'Ketgan mijoz —\nketgan pul'
cap c6 $'Skanerlaysiz —\nsumma o\'zi chiqadi'
cap c7 $'Mijoz kutmaydi'
cap c8 $'Mijoz qaytib\nkeladi'
cap c9 $'Do\'koningizda ham\nnavbat bormi?'
cap l1 'KECHA'
cap l2 'BUGUN — RAOS BILAN'
cap e1 'RAOS'
cap e2 'Kassa va ombor dasturi'
cap e3 'Izohga yozing:'
cap e4 'KASSA'

FB="fontfile=work/fonts/seguibl.ttf"
FS="fontfile=work/fonts/segoeuib.ttf"
FR="fontfile=work/fonts/segoeui.ttf"
CAPSTYLE="$FB:fontsize=78:fontcolor=white:borderw=8:bordercolor=black@0.9:shadowx=0:shadowy=4:shadowcolor=black@0.6:line_spacing=8:text_align=C:x=(w-text_w)/2:y=1290"
fadein() { echo "alpha='if(lt(t,$1+0.15),(t-$1)/0.15,1)':enable='between(t,$1,$2)'"; }
capf() { echo "drawtext=textfile=work/cap/$1.txt:$CAPSTYLE:$(fadein $2 $3)"; }

python tools/labels.py >/dev/null
PYTHONIOENCODING=utf-8 python tools/endcard.py >/dev/null
VF="[0:v]"
VF+="$(capf c1 0.15 2.6),$(capf c2 2.6 4.6),$(capf c3 4.6 6.0),$(capf c4 6.0 7.3),$(capf c5 7.3 10.4),"
VF+="$(capf c6 10.5 13.8),$(capf c7 13.8 15.4),$(capf c8 15.4 17.3),$(capf c9 17.3 19.3)[cap];"
# top labels: rounded pills, centered (KECHA 0-10.4, BUGUN 10.4-19.3)
VF+="[1:v]format=rgba,fade=in:st=0:d=0.3:alpha=1,fade=out:st=10.15:d=0.25:alpha=1[lk];"
VF+="[3:v]format=rgba,fade=in:st=0:d=0.3:alpha=1,fade=out:st=8.6:d=0.3:alpha=1,setpts=PTS+10.4/TB[lb];"
VF+="[cap][lk]overlay=x=(W-w)/2:y=170:eof_action=pass[b0];"
VF+="[b0][lb]overlay=x=(W-w)/2:y=170:eof_action=pass[b1];"
# white flash at 10.4
VF+="color=white:s=1080x1920:d=0.35:r=30,format=rgba,fade=out:st=0:d=0.35:alpha=1,setpts=PTS+10.4/TB[flash];"
VF+="[b1][flash]overlay=eof_action=pass[b2];"
# end card from 19.3
VF+="color=0x05101C:s=1080x1920:d=4.8:r=30,format=rgba,colorchannelmixer=aa=0.84,fade=in:st=0:d=0.35:alpha=1,setpts=PTS+19.3/TB[dark];"
VF+="[b2][dark]overlay=eof_action=pass[b3];"
# end card PNG (logo + kontaktlar + «post tavsifida»), tools/endcard.py
VF+="[2:v]format=rgba,fade=in:st=0:d=0.45:alpha=1,setpts=PTS+19.45/TB[ec];"
VF+="[b3][ec]overlay=0:0:eof_action=pass,format=yuv420p[v]"

# ---------- audio ----------
T=24.0
AF=""
i=4
declare -A VOFF=([1]=0.25 [2]=2.75 [3]=4.75 [4]=7.45 [5]=10.65 [6]=13.95 [7]=17.45)
VIN=""
for k in 1 2 3 4 5 6 7; do
  VIN+=" -i $VOICE_DIR/t$k.wav"
  ms=$(python -c "print(int(${VOFF[$k]}*1000))")
  AF+="[$i:a]aresample=48000,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,adelay=${ms}|${ms},apad=whole_dur=$T[v$k];"
  i=$((i+1))
done
WH=$i; DING=$((i+1))
AF+="[$WH:a]aresample=48000,asetrate=48000*0.65,aresample=48000,volume=0.9,adelay=10150|10150,apad=whole_dur=$T[wh];"
AF+="[$DING:a]aresample=48000,volume=0.5,adelay=19300|19300,apad=whole_dur=$T[dg];"
AF+="anoisesrc=color=pink:amplitude=0.05:d=$T:r=48000,highpass=f=150,lowpass=f=1800,volume=0.18[room];"
AF+="aevalsrc='0.35*sin(2*PI*2200*t)*exp(-70*mod(t,1))':d=7.7:s=48000,adelay=2600|2600,apad=whole_dur=$T[tick];"
AF+="aevalsrc='0.22*sin(2*PI*3400*t)*exp(-110*mod(t,0.19))':d=1.3:s=48000,adelay=4650|4650,apad=whole_dur=$T[calc];"
AF+="aevalsrc='0.5*sin(2*PI*55*t)*exp(-4*t)':d=0.9:s=48000,asplit=2[h1][h2];"
AF+="[h1]apad=whole_dur=$T[hit1];[h2]adelay=10400|10400,apad=whole_dur=$T[hit2];"
AF+="aevalsrc='0.28*sin(2*PI*2750*t)':d=0.09:s=48000,afade=t=out:st=0.07:d=0.02,asplit=2[s1][s2];"
AF+="[s1]adelay=10850|10850,apad=whole_dur=$T[sb1];[s2]adelay=11300|11300,apad=whole_dur=$T[sb2];"
AF+="aevalsrc='0.22*sin(2*PI*1600*t)*lt(mod(t,0.16),0.1)':d=0.3:s=48000,adelay=12750|12750,apad=whole_dur=$T[term];"
AF+="[v1][v2][v3][v4][v5][v6][v7][wh][dg][room][tick][calc][hit1][hit2][sb1][sb2][term]amix=inputs=17:normalize=0:duration=longest,"
AF+="atrim=0:$T,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]"

ffmpeg -v error -y -i work/base.mp4 -loop 1 -framerate 30 -t 10.4 -i work/label_kecha.png -loop 1 -framerate 30 -t 4.6 -i work/endcard.png \
  -loop 1 -framerate 30 -t 8.9 -i work/label_bugun.png $VIN \
  -i /d/Tezcode-preserved/studio/public/sfx/whoosh.wav -i /d/Tezcode-preserved/studio/public/sfx/ding.wav \
  -filter_complex "${VF};${AF}" -map "[v]" -map "[a]" -t $T \
  -c:v libx264 -preset slow -crf 18 -profile:v high -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
echo "DONE $OUT $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")s"
