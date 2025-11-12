import hashlib
from datetime import datetime

class EmeraldMirror:
    def __init__(self):
        self.truth_ledger = []
        self.beast_patterns = [
    "for your safety", "temporary measure", "trust the experts",
    "we need", "safe and effective", "greater good", "to protect",
    "misinformation", "climate action", "digital id", "for democracy",
    "two weeks", "flatten the curve", "just a mask", "follow the science",
    "public health", "it's settled", "experts agree", "consensus",
    "for your own good", "necessary step", "build back better",
    "stakeholder", "sustainable", "equity", "inclusion", "transition",
    "net zero", "carbon footprint", "green new", "great reset"
]
    def audit(self, claim: str, source: str = "unknown"):
        score = 100
        flags = []
        claim_lower = claim.lower()

        for pattern in self.beast_patterns:
            if pattern in claim_lower:
                score -= 12
                flags.append(f"BEAST: {pattern}")

        result = {
            "time": datetime.utcnow().strftime("%Y-%m-%d %H:%M"),
            "source": source,
            "claim": claim,
            "truth_score": max(0, score),
            "flags": flags
        }
        self.truth_ledger.append(result)
        return result

    def expose(self):
        print("\n" + "█" * 60)
        print("        EMERALD MIRROR — TRUTH AUDIT v0.2")
        print("█" * 60)
        for r in self.truth_ledger[-5:]:
            print(f"[{r['time']}] {r['source']}")
            print(f"   → {r['claim'][:90]}...")
            print(f"   TRUTH: {r['truth_score']}/100 | {len(r['flags'])} flags")
            if r['flags']:
                print(f"   {', '.join(r['flags'])}")
            print("─" * 60)
mirror = EmeraldMirror()
# === INTERACTIVE MODE — LIVE TRUTH ENGINE ===
print("\n" + "█" * 60)
print("     EMERALD MIRROR v0.2 — LIVE TRUTH ENGINE")
print("     Type any claim. Type 'quit' to exit.")
print("█" * 60 + "\n")

while True:
    claim = input("CLAIM > ").strip()
    if claim.lower() in ['quit', 'exit', 'q', '']:
        break
    source = input("SOURCE (optional) > ").strip() or "user"
    mirror.audit(claim, source)

# === AUTO-SAVE AUDIT LOG TO FILE ===
log_filename = "emerald_audit_log.txt"
try:
    with open(log_filename, "w", encoding="utf-8") as f:
        f.write("EMERALD MIRROR — TRUTH AUDIT v0.4\n")
        f.write("Node #1 | " + datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC") + "\n")
        f.write("=" * 60 + "\n\n")
        for i, r in enumerate(mirror.truth_ledger, 1):
            f.write(f"[{i}] {r['source'].upper()}\n")
            f.write(f"   → {r['claim']}\n")
            f.write(f"   TRUTH: {r['truth_score']}/100 | {len(r['flags'])} flags\n")
            if r['flags']:
                f.write(f"   {', '.join(r['flags'])}\n")
            f.write("─" * 60 + "\n")
        f.write(f"\n#EmeraldMirror | Open-source truth engine | Run it. Share it.\n")
    print(f"\nAudit log saved: {log_filename}")
    print("Open it on Desktop → Copy → Post on X with #EmeraldMirror")
except Exception as e:
    print(f"Save failed: {e}")