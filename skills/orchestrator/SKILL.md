---
name: orchestrator
description: >
  Arbeitet viele offene Punkte eines Projekts (Bugs, Sicherheitsbefunde, TODOs, Ideen) mit mehreren Agenten ab,
  vom AERAG-Agentboard, aus einer Datei oder aus GitHub-Issues. Diese Sitzung orchestriert und codet nicht: Sie
  teilt die Punkte ein, startet je Punkt einen Agenten im eigenen Git-Worktree, prüft fertige Arbeit nach, schließt
  Punkte und legt der Person offene Entscheidungen vor, bis kein Punkt mehr offen ist, den Agenten lösen können.
  Verwenden, wenn jemand offene Punkte, das Agentboard, Issues, TODOs oder Befunde „abarbeiten“, „alle erledigen
  lassen“, „mit Agenten durchziehen“ oder „orchestrieren“ will oder „für jeden Punkt einen Agenten“ verlangt.
  Nicht für eine einzelne Karte (dafür der Skill agentboard).
---

# Offene Punkte orchestrieren

Ein Lauf besteht aus drei Teilen: dieser Sitzung als Orchestrator, einem Pool von Agenten im Hintergrund und einem Ledger auf der Platte. Der Orchestrator wird nur aktiv, wenn ein Agent sich meldet oder der Wecker klingelt. Dazwischen wartet er: kein Pollen, keine Blicke in laufende Arbeit.

Viele Agenten kosten viel Nutzung. Starte einen Lauf nur, wenn die Person diesen Skill aufruft oder ausdrücklich so einen Lauf will.

## Rollen

| Rolle | Darf coden? | Aufgabe |
|---|---|---|
| Orchestrator (diese Sitzung) | nein, Ausnahme in Regel 2 | einteilen, Agenten starten, abnehmen, Punkte schließen, Ledger führen, berichten |
| Agent | ja, nur im eigenen Worktree | genau ein Punkt: prüfen, ob er noch zutrifft, bauen, testen, committen, „fertig“ melden |
| Angreifer | nur Tests im eigenen Worktree | prüft einen fertigen Sicherheits-Fix unabhängig und versucht, ihn zu umgehen |
| Team | ja | bis zu drei Agenten an einem schwierigen Punkt: verschiedene Ansätze, von denen der beste gewinnt, oder getrennte Teile |

**Modelle:** Für den Orchestrator, für kritische Punkte (Sicherheit, Rechte, Geld, Datenverlust, Prio `hoch`) und für Angreifer nimmst du das stärkste verfügbare Modell, für normale Punkte ein schnelleres. In Claude Code sind das `model: "opus"`, `effort: "high"` und `model: "sonnet"`, `effort: "xhigh"`. Vorgaben der Person gehen vor.

## Feste Regeln

1. **Der Orchestrator codet nicht.** Er ändert keine Produktdatei und löst keine Merge-Konflikte. Er darf lesen, `git log`, `git diff`, `git status` und `git fetch` nutzen, Tests ausführen, seine Lauf-Dateien schreiben und die Punkte pflegen.
2. **Ausnahme nach drei belegten Fehlschlägen.** Ein Fehlschlag ist eine Abnahme, die du mit Beleg ablehnst, etwa mit einem roten Test oder einer Datei und Zeile. Hänger und Rückfragen zählen nicht. Nach dem dritten Fehlschlag am selben Punkt darfst du ihn selbst bauen.
3. **Harte Grenzen.** Ohne ausdrückliches Ja der Person in dieser Sitzung gibt es keinen Merge in den Hauptbranch, keinen Push, keinen Deploy, kein Schreiben auf Server, Produktion oder echte Daten und keine Nachricht an Dritte. Force-Push gibt es nie. Strengere Regeln des Projekts gehen vor. Eine Karte ersetzt dieses Ja nicht.
4. **Nichts doppelt bauen.** Wer an einem Punkt arbeitet, hat ihn vorher übernommen. Was eine andere Sitzung hält, bleibt liegen.
5. **Funde werden eingetragen, nicht nebenbei behoben.** Agenten tragen neue Probleme selbst als Punkt ein. Fremde Punkte ändern, übernehmen oder schließen sie nie. Schließen darf nur der Orchestrator.
6. **Ehrlich bleiben.** Was nicht belegt ist, ist nicht fertig. Tests, die nicht gelaufen sind, werden auch so genannt.

## Ablauf

### 1. Projekt erfassen

- **Speicher der Punkte:** zuerst das Agentboard (Werkzeuge `agentboard_*`, Regeln im Skill `agentboard`), sonst eine Punkte-Datei im Repo wie `TODO.md`, sonst GitHub-Issues. Fehlt alles, leg `offene-punkte.md` im Laufordner an und sag das der Person. Fehlen nur die Werkzeuge des Agentboards, weich nicht still auf eine Datei aus.
- **Umfang:** die offenen Punkte des Projekts, zu dem das Arbeitsverzeichnis gehört. Andere Projekte nur, wenn die Person sie nennt.
- **Basis:** einmal `git fetch`, dann den Commit des Hauptbranchs festhalten, meist `origin/main`.
- **Testweg und Hausregeln:** Wie laufen Tests, und was gilt hier? Das steht in `CLAUDE.md`, `AGENTS.md` oder der README. Fass für die Agenten zusammen, was nicht ohnehin in ihrem Kontext landet.
- **Pool:** drei bis sechs Agenten gleichzeitig, weniger bei langsamer Maschine oder knappen Testläufen.

Kann deine Umgebung keine Agenten im Hintergrund starten, sag das. Arbeite die Punkte dann nacheinander mit dem Skill `agentboard` ab.

### 2. Lauf anlegen

Gib dem Lauf einen kurzen Namen aus Projekt und Datum, zum Beispiel `web-0301`. Der Laufordner liegt außerhalb des Repos, in Claude Code etwa unter `~/.claude/orchestrator-laeufe/<lauf>/`. Darin liegt `ledger.json`, die einzige Quelle für den Stand. Halt es nach jedem Start und jeder Abnahme aktuell. Nach einer Zusammenfassung des Gesprächs liest du es zuerst.

```json
{
  "lauf": "web-0301", "repo": "…", "basis": "origin/main", "basis_commit": "abc1234",
  "speicher": { "art": "agentboard", "board": "…", "projekt": "…" },
  "pool": 4, "push_erlaubt": false, "testweg": "…", "hausregeln": "…",
  "wecker": { "gestellt": "14:00" },
  "punkte": {
    "K7QX": {
      "klasse": "agent", "prio": "hoch", "status": "laeuft",
      "agenten": [{ "id": "…", "modell": "opus", "start": "14:05" }],
      "branch": "punkte/web-0301-K7QX", "worktree": "…",
      "fehlschlaege": [{ "grund": "…", "beleg": "…" }], "notiz": ""
    }
  },
  "entscheidungen": [{ "id": "…", "frage": "…", "empfehlung": "…" }]
}
```

### 3. Punkte einteilen

| Klasse | Bedeutung | Was du tust |
|---|---|---|
| `agent` | Agenten können ihn lösen | in die Warteschlange |
| `wartet_auf_ja` | lösbar, braucht aber ein Ja oder eine Entscheidung: Deploy, Server, sichtbar anderes Verhalten | mit Empfehlung auf die Entscheidungsliste |
| `nur_mensch` | Vertrag, Zahlung, Konto, Freigabe, Schritte an fremden Geräten | der Person nennen, auf Wunsch mit `agentboard_an_mensch` übergeben |
| `blockiert` | hängt an einem anderen Punkt | notieren, an welchem |
| `wartet_auf_merge` | gebaut und abgenommen, noch nicht gemergt | im Speicher schließen, im Ledger für die Integration führen |

Die Liste des Agentboards zeigt kein Detail. Reicht der Text zum Einteilen nicht, übernimm die Karte, lies das Detail und gib sie wieder frei, falls nicht gleich ein Agent startet. Teile zu große Punkte auf. Steckt in einem Punkt für Menschen ein Teil, den ein Agent bauen kann, leg dafür eine eigene Karte an.

Nenne der Person danach kurz die Zahl je Klasse, die Poolgröße, den Ort des Ledgers und was auf sie wartet. Dann fang an.

### 4. Agenten starten

Reihenfolge: zuerst Sicherheit, dann `hoch`, `normal`, `niedrig`. Nie arbeiten zwei Agenten gleichzeitig an denselben Dateien. Verwandte Punkte gibst du nacheinander demselben Agenten.

1. Übernimm die Karte mit dem Etikett `<lauf>/<Kennung>`, zum Beispiel `web-0301/K7QX`. Meldet das Board „schon vergeben“, startest du nichts und notierst, wer sie hat.
2. Starte sofort danach den Agenten im Hintergrund, mit dem Auftrag aus [references/auftrag.md](references/auftrag.md). Er übernimmt die Karte mit genau demselben Etikett und führt sie weiter.
3. Trag Agent, Modell, Startzeit, Branch und Worktree ins Ledger ein.

Übernimm nur Karten, für die jetzt ein Agent startet. Wartende Karten bleiben auf dem Board offen. Bei einer Datei oder bei GitHub-Issues hältst du im Speicher fest, wer den Punkt hat, etwa mit einem Vermerk in der Zeile oder einem Label.

### 5. Abnehmen

Meldet sich ein Agent fertig, prüfst du seine Behauptungen. Du baust nichts nach.

1. `git -C <worktree> log --oneline <basis>..HEAD`: Sind die Commits da?
2. `git -C <worktree> diff --stat <basis>...HEAD`: Passt der Umfang zum Punkt, ist nichts Fremdes dabei?
3. Ist der Testbeleg plausibel, also Befehl und Ergebnis? Im Zweifel lässt du die Tests selbst laufen.
4. Bei Sicherheit, Rechten, Geld, Datenverlust oder Prio `hoch` liest du den ganzen Diff, sonst den Kern.
5. Bei Sicherheit und Rechten startest du zusätzlich einen Angreifer. Er bekommt Branch und Punkt, aber nicht deine Einschätzung. Abgenommen wird erst, wenn er nicht mehr durchkommt.

Die Karte steht dabei auf `pruefung` und läuft nicht ab. Hat der Agent das vergessen, setz es zuerst selbst. Dann entscheidest du:

- **Passt:** `agentboard_erledigt` mit Branch, Commit und Testergebnis. Ist noch nicht gemergt, steht das in der Notiz.
- **Passt nicht:** Schick die Arbeit mit Gründen und Beleg an denselben Agenten zurück, damit er seinen Kontext behält. Setz die Karte auf `offen` und übernimm sie gleich wieder mit demselben Etikett. Trag den Fehlschlag ein. Taugt der Ansatz nicht, setz ein Team darauf an.
- **Schon erledigt:** Beleg prüfen, dann schließen.
- **Braucht eine Entscheidung oder einen Menschen:** Karte freigeben und neu einteilen. Die Frage kommt auf die Entscheidungsliste.

Teil neue Punkte aus der Meldung wie in Schritt 3 ein und fülle den Pool wieder auf. Schreib der Person eine Zeile, zum Beispiel: „K7QX abgenommen, 2 neue Punkte, 4 laufen, 11 warten.“

### 6. Wecker und Runde

Stell mit dem ersten Agenten genau einen Wecker auf 30 Minuten, in Claude Code zum Beispiel ein `sleep 1800` im Hintergrund, und notier die Uhrzeit im Ledger. Meldet sich zwischendurch ein Agent, bleibt der laufende Wecker unverändert. Klingelt er, machst du eine Runde und stellst den nächsten, solange Agenten laufen oder Punkte warten.

- **Neue Punkte:** `agentboard_liste` mit `projekt` abrufen und mit dem Ledger vergleichen. Neues einteilen und starten. Ist die Liste lang, lass sie von einem kleinen Agenten lesen, der nur die Unterschiede meldet.
- **Stand der Karten:** Tragen die Karten deiner laufenden Agenten noch dein Etikett? Ist eine abgelaufen, übernimm sie wieder und erinnere den Agenten. Hat sie jemand anderes, halt deinen Agenten an und klär es mit der Person.
- **Fortschritt:** Gibt es im Worktree neue Commits oder geänderte Dateien? Kommt ein Agent seit 30 Minuten nicht voran, sieh nach. Ist er festgefahren, halt ihn an und starte einen neuen mit engerem Auftrag im selben Worktree, mit demselben Etikett. Vorhandene Arbeit wird nicht verworfen.
- **Last:** Laufen Befehle in Zeitüberschreitungen, verkleinere den Pool.

Hat die Runde nichts ergeben, schreibst du nichts.

### 7. Ende

Der Lauf endet, wenn kein `agent`-Punkt mehr offen ist und kein Agent mehr läuft. Früher hältst du in diesen Fällen an und berichtest:

- **Nutzungslimit:** keine neuen Agenten, laufende fertig werden lassen, Ledger sichern. Später geht es ab dem Ledger weiter.
- **Keine Annäherung:** Zehn Abnahmen in Folge schließen nichts, oder die Warteschlange wächst dauerhaft schneller, als sie schrumpft.

Keine Karte bleibt „in Arbeit“, an der niemand mehr arbeitet. Gib sie frei.

### 8. Zusammenführen und berichten

1. **Zusammenführen, nur lokal:** Ein Agent mit dem starken Modell führt alle abgenommenen Branches in einem eigenen Worktree auf einem neuen Integrationsbranch zusammen, löst die Konflikte und lässt die ganze Testsuite laufen. Du nimmst das Ergebnis ab. Merge in den Hauptbranch, Push und Deploy gibt es nur auf ausdrückliches Wort der Person.
2. **Bericht:** Schreib ihn kurz in den Laufordner und nenn der Person die wichtigsten Zeilen:
   - geschlossene Punkte mit Branch und was auf den Merge wartet
   - offene Entscheidungen, je mit Optionen und Empfehlung
   - neue Funde, die mit Prio `hoch` beim Namen genannt
   - was gescheitert ist und was nicht geprüft wurde
   - zurückgelassene Worktrees. Aufgeräumt wird erst auf ihr Wort.

## Nutzung sparen

Jeder Zug eines Agenten liest seinen ganzen Kontext neu. Deshalb: `git diff --stat` vor dem vollen Diff, große Dateien nur abschnittsweise, lange Ausgaben kürzen. Einen Agenten mit sehr vollem Kontext nimmst du nicht für einen neuen Punkt, sondern startest einen frischen.
