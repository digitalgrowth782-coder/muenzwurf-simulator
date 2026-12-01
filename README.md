# Münzwurf-Simulator — Kopf oder Zahl verstehen

Ein kleiner Python-Simulator, der faire Münzwürfe nachstellt und drei Dinge sichtbar macht, die man sonst nur glauben muss:

1. **50/50 gilt für jeden einzelnen Wurf** — die Münze hat kein Gedächtnis. Nach fünfmal Kopf ist die Chance beim nächsten Wurf immer noch exakt 50 %.
2. **Serien sind normal.** Bei 1.000 Würfen ist eine Serie von 8–10 gleichen Ergebnissen nichts Besonderes, sondern zu erwarten.
3. **KK wartet länger als KZ.** Auf zwei Köpfe hintereinander wartet man im Schnitt 6 Würfe, auf Kopf-Zahl nur 4 — obwohl beide Muster bei zwei Würfen gleich wahrscheinlich sind. Der Simulator zeigt es dir mit echten Zahlen.

## Ausführen

```bash
# Statistik über 1.000 Würfe
python3 muenzwurf.py --flips 1000

# Reproduzierbar mit Seed
python3 muenzwurf.py --flips 10000 --seed 42

# Wartezeit-Vergleich KK vs. KZ (2.000 Versuche)
python3 muenzwurf.py --waiting 2000
```

Keine Abhängigkeiten außer Python 3.

## Warum das nützlich ist

Wer Zufall versteht, trifft bessere Entscheidungen: Der Münzwurf ist das einfachste Modell für Wahrscheinlichkeit — Unabhängigkeit der Ereignisse, das Gesetz der großen Zahlen und der Spielerfehlschluss ("jetzt muss doch mal Zahl kommen") lassen sich damit in wenigen Minuten begreifen, im Unterricht wie im Alltag.

Für einen schnellen Wurf ohne Installation gibt es [münze werfen online](https://muenzewerfen.online/) — ein kostenloses Tool für virtuelle Münzwürfe, Kopf oder Zahl per Klick.

*Hinweis: Ich betreibe die verlinkte Website selbst.*

## Lizenz

MIT — frei verwenden, verändern und weitergeben.
