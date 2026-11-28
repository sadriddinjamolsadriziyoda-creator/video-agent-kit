"""RAOS navbat reel — Muxlisa AI TTS (https://service.muxlisa.uz/api/v2/tts).

Kalit: MUXLISA_API_KEY muhit o'zgaruvchisi yoki  D:/RAOS_REELS/navbat/.muxlisa_key  fayli (bitta qator).
Ishga tushirish:  python tools/tts_muxlisa.py [speaker]   # 1 = Asomiddin (erkak), 0 = Maftuna (ayol)
Natija: voice/muxlisa-<speaker>/t1..t7.wav  (jimlik kesilgan, slotga sig'dirilgan)
"""
import json, os, subprocess, sys, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEAKER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
OUT = ROOT / "voice" / f"muxlisa-{SPEAKER}"
OUT.mkdir(parents=True, exist_ok=True)

key = os.environ.get("MUXLISA_API_KEY", "").strip()
kf = ROOT / ".muxlisa_key"
if not key and kf.exists():
    key = kf.read_text(encoding="utf-8").strip()
if not key:
    sys.exit("XATO: API kalit topilmadi (MUXLISA_API_KEY yoki .muxlisa_key)")

# (matn, slotdagi maksimal davomiylik, s) — build.sh dagi VOFF bilan mos
LINES = [
    ("Bu mijoz endi qaytib kelmaydi.", 2.30),
    ("Sababi — kassadagi navbat.", 1.85),
    ("Kalkulyator, daftar, narxni eslash...", 2.50),
    ("Har bir ketgan mijoz — kassadan chiqib ketgan pul.", 2.90),
    ("RAOS bilan esa: skanerlaysiz — summa o‘zi chiqadi.", 3.10),
    ("Mijoz kutmaydi. Mijoz qaytib keladi.", 3.30),
    ("Do‘koningizda ham navbat bormi? Havola va kontaktlar — post tavsifida.", 6.30),
]
ONLY = {int(x) for x in os.environ.get("ONLY", "").split(",") if x.strip()}  # masalan ONLY=7


def tts(text: str, path: Path):
    body = json.dumps({"text": text, "speaker": SPEAKER}).encode("utf-8")
    req = urllib.request.Request("https://service.muxlisa.uz/api/v2/tts", data=body, method="POST",
                                 headers={"Content-Type": "application/json", "x-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
            ctype = r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        sys.exit(f"XATO {e.code}: {e.read()[:300].decode('utf-8', 'ignore')}")
    if "json" in ctype:
        sys.exit(f"Kutilmagan javob: {data[:300].decode('utf-8', 'ignore')}")
    path.write_bytes(data)


def dur(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse")

for i, (text, slot) in enumerate(LINES, 1):
    if ONLY and i not in ONLY:
        continue
    raw, out = OUT / f"v{i}.wav", OUT / f"t{i}.wav"
    tts(text, raw)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", TRIM, "-ar", "48000", "-ac", "1", str(out)],
                   check=True)
    d = dur(out)
    note = ""
    if d > slot:  # slotga sig'dirish (ko'pi bilan 1.15x tezlatish)
        k = min(d / slot, 1.15)
        tmp = OUT / f"t{i}_fit.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-af", f"atempo={k:.3f}", str(tmp)], check=True)
        tmp.replace(out)
        note = f"  (tezlatildi x{k:.2f}, endi {dur(out):.2f}s)"
    print(f"t{i} {d:.2f}s / slot {slot}s{note}  {text}")
print("OK ->", OUT)
