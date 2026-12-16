
MIN_WORDS = 3

MAX_CHARS = 20000

def validate_text(text: str) -> str | None:
    if not text or not text.strip():
        return "Введите текст новости."
    if len(text) > MAX_CHARS:
        return f"Текст слишком длинный (максимум {MAX_CHARS} символов)."
    if len(text.split()) < MIN_WORDS:
        return (
            f"Текст слишком короткий: нужно минимум {MIN_WORDS} слова, "
            "чтобы определить тему."
        )
    return None
