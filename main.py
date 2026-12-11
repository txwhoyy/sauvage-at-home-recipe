import os

ENTRY = """DIY Sauvage-Inspired Recipe (25 ml EDP)
Notes: top Calabrian bergamot; heart Sichuan pepper, lavender, star anise; base ambroxan, vanilla.
Concentrate (5.00 ml): bergamot oil (FCF) 1.50 ml; lavender oil 1.20 ml; Sichuan pepper oil 0.30 ml; star anise oil 0.15 ml; ambroxan 10% in DPG 1.60 ml; vanilla absolute 10% in DPG 0.25 ml.
Mix in a glass vial, gloves on. Base first: ambroxan + vanilla, stir 30 seconds; heart next: Sichuan pepper, star anise, lavender; top last: bergamot. Cap; macerate 14 days dark/cool (18-22 C), shake 10 seconds daily for 7 days.
Dilute: 5.00 ml concentrate + 20.00 ml perfumer's alcohol (96% ethanol) = 25.00 ml at 20% EDP. Rest 7 more days dark/cool, shaking daily; test on a blotter first.
Safety: patch-test 24 hours; stop if irritated. Flammable: keep from flame/heat. Mix ventilated, avoid eyes, keep from children. Store dark, cool, upright. FCF bergamot cuts phototoxicity; avoid sun on sprayed skin 12 hours.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
