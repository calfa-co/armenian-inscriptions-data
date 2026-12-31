# Armenian inscriptions — data

The inscription notices of the *Corpus Inscriptionum Armenicarum*, as structured
data. A vision-language model read the printed pages; the Calfa team then made a
manual correction pass over all ten volumes, against the printed pages (December
2026).

## What is here

| | |
|---|---|
| `notices.jsonl` | the notices, one per line, with the team's corrections |
| `corrections.json` | corrections made on the site: they take the place of the text of `notices.jsonl`. Also the drawing and the photographs of each notice |
| `introductions.jsonl` | the introductions to the places, with the notices each one covers |
| `places.tsv` | one row per place: Armenian and English names, district, coordinates and how exact they are, Wikipedia, Soviet Armenian Encyclopedia |

The model's own reading stays available: `raw_text` in each notice (47 have none),
and the first version of the whole file in commit
[`4f14a37`](https://github.com/calfa-co/armenian-inscriptions-data/tree/4f14a37).

## Dates corrected against the book

In 25 notices the book prints a year that does not match the date in Armenian
letters. The text here is corrected; the drawing printed beside it confirms 21 of
them. The reading of the book is in parentheses.

| Volume | Notices |
|---|---|
| III | 112: 1609 (1639) · 245: 1146 (1246) · 279: 1433 (1333) · 354: 967 (964) · 436: 1235 (1245) · 541: ՋՁԲ (ՋԾԲ) |
| IV | 14: 1582 (1586) · 306: 1540 (1550) · 325: 1531 (1541) · 371: 1536 (1546) · 553: 1517 (1515) · 591: 1537 (1637) · 630: 1710 (1770) · 1068: ՋԺԵ (ՋՂԵ) · 1293: 1270 (1260) · 1445: 1718 (1618) |
| V | 24: 1718 (1618) · 108: 1632 (1642) · 129: 1311 (1321) · 332: 1650 (1640) · 816: 1834 (1844) · 893: 1611 (1511) · 964: 1628 (1608) · 1024: 1154 (1054) · 1057: ՇԾԵ (ՇԾԷ) |

## Correcting a notice

Use the site, [epigraphy.calfa.fr](https://epigraphy.calfa.fr/) — it shows the
catalogue page beside the transcription and writes the correction in the form
this repository expects. Open a notice, press **Edit**, then **Send to GitHub**:
it opens a pre-filled issue. You need a GitHub account; the site will prompt you
to sign in or register.

A workflow then validates the issue. It refuses rather than guesses: an unknown
notice, a field that is not correctable, a crop box outside the page, or a
transcription whose diplomatic brackets do not balance is rejected with an
explanation.

- **Members of the team** (write access to this repository) have their
  correction committed straight away, crediting them as co-author.
- **Everyone else** gets a pull request from `correction/<issue>`. An editor
  checks it against the scan; merging publishes it and records the editor as
  `approved_by`, closing declines it. Editing the issue updates the pull request
  while it is open. One contributor can have at most 50 corrections awaiting
  review; beyond that, new ones are put on hold.

A published correction goes into `corrections.json`. Until then, a proposal waits
in a file of its own, `corrections/<id>.json`, on its pull request.

## Diplomatic notation

Transcriptions are diplomatic. These marks are data, not formatting, and are
preserved exactly:

| mark | meaning |
|---|---|
| `⎡ ⎤` | letters restored by the editor |
| `⎣ ⎦` | an error or omission on the stone |
| `[ ]` | extraneous characters |
| `...` | letters destroyed, count unknown |
| `/` | a line boundary on the stone |

Do not modernise the Armenian, normalise the characters, or replace these
brackets with ordinary parentheses.

## Images

Page scans are not in this repository — they are served separately; see the project notes.
