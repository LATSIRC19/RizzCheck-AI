import re

SLANG_TO_FORMAL = {
    r"\bno cap\b": "honestly",
    r"\bfr fr\b": "truly",
    r"\bfr\b": "for real",
    r"\bcooked\b": "in trouble",
    r"\bbestie\b": "friend",
    r"\blowkey\b": "quietly",
    r"\bhighkey\b": "definitely",
    r"\bdelulu\b": "unrealistic",
    r"\brn\b": "right now",
    r"\bidk\b": "I am unsure",
    r"\bomg\b": "oh my goodness",
    r"\bk\b": "understood",
}

class MessageRewriter:
    def rewrite_all(self, message: str) -> dict:
        msg = str(message or "").strip()
        if not msg:
            return {"chill": "", "professional": "", "shakespeare": ""}

        chill = re.sub(r"[!?]+$", "", msg)
        chill = re.sub(r"\.$", "", chill)
        if len(chill.split()) <= 2:
            chill = "Sounds good to me, let's lock it in!"
        else:
            chill = f"Hey, {chill[0].lower() + chill[1:]} — no stress either way!"

        prof = msg
        for pattern, replacement in SLANG_TO_FORMAL.items():
            prof = re.sub(pattern, replacement, prof, flags=re.IGNORECASE)
        prof = re.sub(r"[!]{2,}", ".", prof)
        prof = prof[0].upper() + prof[1:]
        if not prof.endswith((".", "!", "?")):
            prof += "."
        prof = f"Hello, {prof[0].lower() + prof[1:]} Thank you for the update."

        shake = prof.replace("Hello,", "Hark, noble companion!").replace("Thank you for the update.", "May fortune favor our next parley!")
        shake = re.sub(r"\byou\b", "thou", shake, flags=re.IGNORECASE)
        shake = re.sub(r"\byour\b", "thy", shake, flags=re.IGNORECASE)

        return {"chill": chill, "professional": prof, "shakespeare": shake}
