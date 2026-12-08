import gradio as gr
from src.tone_analyzer import RizzToneAnalyzer
from src.style_rewriter import MessageRewriter

analyzer = RizzToneAnalyzer()
rewriter = MessageRewriter()

def evaluate_text(message):
    res = analyzer.analyze_pragmatics(message)
    rewrites = rewriter.rewrite_all(message)
    v = res["vader"]
    cues_md = "\n".join([f"- {c}" for c in res["cues"]])
    report = (
        f"### Detected Vibe: **{res['tone']}** ({res['confidence']}% confidence)\n"
        f"**VADER Sentiment:** Compound `{v.get('compound', 0):.2f}` "
        f"(Pos: `{v.get('pos', 0):.2f}`, Neu: `{v.get('neu', 0):.2f}`, Neg: `{v.get('neg', 0):.2f}`)\n\n"
        f"**Pragmatic Cues Detected:**\n{cues_md}\n\n"
        f"**Closest Training Benchmark:** {res['closest_vibe']}"
    )
    return report, rewrites["chill"], rewrites["professional"], rewrites["shakespeare"]

demo = gr.Interface(
    fn=evaluate_text,
    inputs=gr.Textbox(lines=3, placeholder="Paste a text or DM before you hit send (e.g., 'Sure.' or 'bestie we are so cooked rn')...", label="Your Draft Message"),
    outputs=[
        gr.Markdown(label="NLP Pragmatics & Tone Diagnosis"),
        gr.Textbox(label="Option 1: Chill & Confident Rewrite"),
        gr.Textbox(label="Option 2: Polite & Professional Rewrite"),
        gr.Textbox(label="Option 3: Dramatic Shakespearean Rewrite"),
    ],
    title="RizzCheck AI — The Text-Message & DM Tone Coach",
    description="Powered by TF-IDF + Logistic Regression Tone Classification, VADER Sentiment & Pragmatic Cue Detection, and Multi-Style NLP Rewriting.",
    examples=[
        ["Sure."],
        ["bestie we are so cooked for tomorrow's quiz fr fr"],
        ["no worries at all, I will just do everything myself."],
        ["OMG!! Are you free tonight?? Text me back ASAP!!"]
    ]
)

if __name__ == "__main__":
    demo.launch(share=True)
