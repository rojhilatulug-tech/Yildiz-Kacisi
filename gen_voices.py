# Kullanım (bilgisayarında, bir kere):
#   pip install edge-tts
#   python gen_voices.py
# audio/ klasörüne tüm seslendirmeler mp3 olarak çıkar. Sonra audio klasörünü GitHub'a yükle.
import asyncio, json, os
import edge_tts

VOICE = "tr-TR-AhmetNeural"  # erkek Türkçe ses
STYLE = {  # kim konuşuyorsa (rate, pitch)
    "Pilot": ("-5%", "+0Hz"),
    "Anlatıcı": ("-12%", "-6Hz"),
    "Sistem": ("-10%", "-10Hz"),
}
BOSS = ("-15%", "-28Hz")  # diğer herkes = düşman/boss, daha kalın ve yavaş

def hid(t):
    h = 5381
    for ch in t:
        h = ((h * 33) ^ ord(ch)) & 0xFFFFFFFF
    return format(h, "x")

async def main():
    os.makedirs("audio", exist_ok=True)
    for v in json.load(open("voices.json", encoding="utf-8")):
        out = f"audio/{hid(v['text'])}.mp3"
        if os.path.exists(out):
            continue
        rate, pitch = STYLE.get(v["who"], BOSS)
        await edge_tts.Communicate(v["text"], VOICE, rate=rate, pitch=pitch).save(out)
        print("tamam:", out)

asyncio.run(main())
