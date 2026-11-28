"""RAOS navbat reel — har bir gap uchun alohida TTS (edge-tts) va davomiylik."""
import asyncio, json, subprocess, sys
from pathlib import Path
import edge_tts

VOICE = sys.argv[1] if len(sys.argv) > 1 else "uz-UZ-SardorNeural"
RATE = sys.argv[2] if len(sys.argv) > 2 else "+4%"
OUT = Path(__file__).resolve().parent.parent / "voice" / VOICE
OUT.mkdir(parents=True, exist_ok=True)

LINES = [
    "Bu mijoz endi qaytib kelmaydi.",
    "Sababi — kassadagi navbat.",
    "Kalkulyator, daftar, narxni eslash...",
    "Har bir ketgan mijoz — kassadan chiqib ketgan pul.",
    "RAOS bilan esa: skanerlaysiz — summa o'zi chiqadi.",
    "Mijoz kutmaydi. Mijoz qaytib keladi.",
    "Do'koningizda ham navbat bormi? Izohga «KASSA» deb yozing.",
]


def dur(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    return float(r.stdout.strip())


async def main():
    meta = []
    for i, t in enumerate(LINES, 1):
        p = OUT / f"v{i}.mp3"
        await edge_tts.Communicate(t, VOICE, rate=RATE).save(str(p))
        meta.append({"i": i, "text": t, "file": str(p), "dur": round(dur(p), 3)})
    (OUT / "lines.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    for m in meta:
        print(m["i"], m["dur"], m["text"])
    print("TOTAL", round(sum(m["dur"] for m in meta), 2))

asyncio.run(main())
