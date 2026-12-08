import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics.pairwise import cosine_similarity

nltk.download("vader_lexicon", quiet=True)

TRAINING_DATA = [
    ("k", "Dry / Left-on-Read Energy"),
    ("sure.", "Dry / Left-on-Read Energy"),
    ("ok.", "Dry / Left-on-Read Energy"),
    ("whatever you want.", "Dry / Left-on-Read Energy"),
    ("cool.", "Dry / Left-on-Read Energy"),
    ("idk maybe", "Dry / Left-on-Read Energy"),
    ("fine.", "Passive-Aggressive"),
    ("no worries at all, I will just do everything myself.", "Passive-Aggressive"),
    ("per my last text, I already told you.", "Passive-Aggressive"),
    ("must be nice.", "Passive-Aggressive"),
    ("interesting choice.", "Passive-Aggressive"),
    ("oh so now you reply?", "Passive-Aggressive"),
    ("OMG!! Are you free tonight?? Text me back ASAP!!", "Overly Eager"),
    ("Heyyy!! Just checking in again!! Did you see my last 4 messages??", "Overly Eager"),
    ("Please reply when you can I really really want to hang out!!", "Overly Eager"),
    ("You are literally my favorite person ever!!", "Overly Eager"),
    ("You crushed that presentation today, proud of you!", "Wholesome & Supportive"),
    ("Take your time resting up, let me know if you need soup!", "Wholesome & Supportive"),
    ("Hope your exam goes great today, you got this!", "Wholesome & Supportive"),
    ("Thank you so much for helping me study earlier!", "Wholesome & Supportive"),
    ("bro I just accidentally joined the wrong Zoom with my camera on", "Chaotic & Unhinged"),
    ("no cap I am surviving on iced coffee and sheer delusion rn", "Chaotic & Unhinged"),
    ("bestie we are so cooked for tomorrow's quiz fr fr", "Chaotic & Unhinged"),
    ("why did I just send that to the group chat instead of my mom", "Chaotic & Unhinged"),
]

class RizzToneAnalyzer:
    def __init__(self):
        self.sia = SentimentIntensityAnalyzer()
        self.word_vec = TfidfVectorizer(ngram_range=(1, 2), max_features=1000)
        self.clf = LogisticRegression(max_iter=1000, random_state=42)
        texts = [t for t, _ in TRAINING_DATA]
        labels = [l for _, l in TRAINING_DATA]
        X = self.word_vec.fit_transform(texts)
        self.clf.fit(X, labels)
        self.ref_texts = texts
        self.ref_labels = labels
        self.ref_mat = X

    def analyze_pragmatics(self, message: str) -> dict:
        msg = str(message or "").strip()
        if not msg:
            return {"tone": "Empty", "confidence": 0.0, "vader": {}, "cues": [], "closest_vibe": ""}

        X_msg = self.word_vec.transform([msg])
        pred_tone = self.clf.predict(X_msg)[0]
        probs = self.clf.predict_proba(X_msg)[0]
        conf = round(float(max(probs)) * 100, 1)

        cues = []
        if len(msg.split()) <= 2:
            cues.append("Ultra-short reply (high 'left-on-read' risk)")
        if msg.endswith(".") and len(msg.split()) <= 4:
            cues.append("Trailing period on short text (reads stern or passive-aggressive)")
        if msg.count("!") >= 2 or msg.count("?") >= 2:
            cues.append("Multiple punctuation marks (high urgency / eager energy)")
        if any(w.isupper() and len(w) > 2 for w in msg.split()):
            cues.append("ALL-CAPS emphasis detected")
        if any(s in msg.lower() for s in ["no cap", "fr", "cooked", "rizz", "bestie", "delulu", "lowkey"]):
            cues.append("Gen Z lexicon detected")

        if len(msg.split()) <= 2 and msg.endswith("."):
            pred_tone = "Dry / Left-on-Read Energy"
            conf = max(conf, 88.5)

        vader = self.sia.polarity_scores(msg)
        sims = cosine_similarity(X_msg, self.ref_mat)[0]
        best_idx = int(sims.argmax())

        return {
            "tone": pred_tone,
            "confidence": conf,
            "vader": vader,
            "cues": cues if cues else ["Balanced conversational phrasing"],
            "closest_vibe": f"'{self.ref_texts[best_idx]}' ({self.ref_labels[best_idx]})"
        }
