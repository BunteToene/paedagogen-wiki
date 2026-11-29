"""Lesezeit für Texteinblendungen in Videos.

Regel (Wunsch der Person, 29.11.2026): Jeder Text muss entspannt lesbar sein.
Wir rechnen mit 2,5 Wörtern pro Sekunde plus 1,2 s zum Hinschauen, mindestens 2,5 s.
Lieber weniger Text pro Einblendung als zu schnelle Wechsel.
"""
import re

WPS, BASE, MIN = 2.5, 1.2, 2.5


def words(text: str) -> int:
    text = re.sub(r"<[^>]+>|&\w+;", "", text or "")
    return len(re.findall(r"\w+", text))


def lesezeit(*texts: str) -> float:
    n = sum(words(t) for t in texts)
    return round(max(MIN, BASE + n / WPS), 1)


def carousel_durations(design: dict) -> list:
    """Dauer pro Bild für ein Short aus Karussell-Bildern (Titel, Punkte, Abschluss)."""
    d = [lesezeit(design.get("title", ""), design.get("badge", ""), design.get("sub", ""))]
    d += [lesezeit(a, b) for a, b in design.get("items", [])]
    d.append(lesezeit(design.get("cta", ""), "Speicher dir den Beitrag.", design.get("share", ""),
                      "Folge dem Pädagogen-Wiki"))
    return d
