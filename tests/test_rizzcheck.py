import sys
sys.path.insert(0, ".")
from src.tone_analyzer import RizzToneAnalyzer
from src.style_rewriter import MessageRewriter

def test_tone_and_rewriter():
    ta = RizzToneAnalyzer()
    res = ta.analyze_pragmatics("Sure.")
    assert res["tone"] == "Dry / Left-on-Read Energy"
    rw = MessageRewriter().rewrite_all("no cap we are cooked rn")
    assert "honestly" in rw["professional"].lower()
    assert "thou" in rw["shakespeare"].lower() or len(rw["shakespeare"]) > 10
