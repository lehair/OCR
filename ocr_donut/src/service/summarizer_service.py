# src/service/summarizer_service.py
class SummarizerService:
    def summarize(self, text: str) -> str:
        text = text or ""
        if not text.strip():
            return ""
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        summary = "\n".join(lines[:3]) if len(lines) >= 3 else text[:300] + ("..." if len(text) > 300 else "")
        return summary