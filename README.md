# `.ailog` — portable format for AI agent transcripts

> "Don't build agents you can't answer for." — Addy Osmani

A vendor-neutral `.ailog` JSON format + Python/JS library for capturing, replaying, and fine-tuning on AI agent sessions. Open-source, MIT-licensed, built by [Andie Kobbie](https://github.com/andiekobbie).

## Quick start

```bash
pip install ailog
ailog init                          # scaffold a project
ailog import chrome-devtools --profile=Default
ailog search "smtpjs"
ailog finetune --from=local --base=phi-4-mini --target=cpu
ailog render --out=./session.md
```

## What's in this repo

```
ailog.dev/
├── benchmarks/          # community-submitted hardware data
│   ├── index.html       # the live benchmark page
│   └── data/baseline.json
├── buy/                 # vendor-neutral hardware advisor
│   └── index.html
├── cli/
│   └── ailog_hardware.py
└── docs/
    └── affiliate-strategy.md

scripts/
└── ailog_hardware.py    # CLI: budget + use case → recommendation

docs/
└── affiliate-strategy.md
```

## Why this exists

Three things, simultaneously:

1. **Format lock-in is real.** Chrome removed its "Export conversation" button in v149. Your AI history is in vendor databases you don't own.
2. **Edge fine-tuning is missing in the market.** Unsloth works on GPU. Olive works everywhere. Nobody ships them together as one CLI.
3. **Every agent task you do is a piece of training data you can't keep.** Your prompts, the agent's thoughts, the actions, the verifications — gone when the tool changes.

`.ailog` is the smallest thing that fixes all three.

## The schema (excerpt)

```json
{
  "$schema": "https://ailog.dev/schema/v1.json",
  "id": "afjcardiff-seedlegals-2026-07-03",
  "agent": { "name": "chrome-devtools-ai", "version": "149.0.7827.201" },
  "context": { "url": "https://afjcardiff.com/index.php" },
  "entries": [
    { "type": "user-query", "text": "in what kind of stack was this site entirely coded?" },
    { "type": "context", "details": [{ "title": "Data used", "text": "Element's uid is 54..." }] },
    { "type": "thought", "text": "I need to identify the tech stack by looking at the scripts..." },
    { "type": "action", "code": "const scripts = Array.from(...).map(...)", "output": "..." },
    { "type": "answer", "text": "Based on the architectural patterns, the site is built using..." },
    { "type": "side-effect", "text": "Updated styles.css line 142" }
  ]
}
```

Full schema: `ailog.dev/spec/v1.json` (v0.1 — drafted, not committed yet)

## The stack we're replacing (or playing nicely with)

| Tool | Status | Our position |
|---|---|---|
| Chrome DevTools AI | Still works (Chrome 148) | Import via `ailog import chrome-devtools` |
| Chrome DevTools AI | Removed (Chrome 149+) | Use our DOM-walker snippet |
| Cursor | Closed format | Conversions coming |
| ChatGPT | JSON export only | Import works |
| Claude | Text only | Import via clipboard |
| Google AI Studio | JSON via Drive (you rename it) | Direct import |

## Quick benchmark matrix (live: ailog.dev/benchmarks)

| Hardware | tok/s | Train (3B QLoRA) | Power | Repair |
|---|---|---|---|---|
| RTX 4090 | 195 | 18 min | 380 W | 10/10 |
| RTX 3090 (used) | 132 | 32 min | 285 W | 10/10 |
| M3 Max (16GB) | 78 | 45 min | 78 W | 4/10 |
| Snapdragon X Elite | 42 | 8h (NPU) | 23 W | 6/10 |
| GTX 1050 (2017) | 6.2 | 12 h | 65 W | — |
| Raspberry Pi 5 | 2.3 | 3-5 days | 7 W | 10/10 |
| Colab T4 (free) | — | 90 min | cloud | — |

Submit your numbers: `ailog bench submit` or the form on `/benchmarks/`.

## Ethics

- Vendor-neutral — we don't gate by tool
- No telemetry — your `.ailog` corpus is your data
- All commits auditable — every benchmark is reproducible or marked `reproducible: false`
- Funded by affiliate commissions on `/buy/`, not VC
- RAEng-relevant IP strategy (see `docs/affiliate-strategy.md`)

## Roadmap

- [v0.1] Chrome DevTools importer (this repo)
- [v0.2] Cursor / Anthropic / AI Studio importers
- [v0.3] `ailog finetune` orchestrator (Unsloth + Olive + Colab)
- [v0.4] `.ailog → Fara-7B` training format exporter
- [v0.5] Web viewer at `ailog.dev/`
- [v0.6] Federated adapter sync

## License

MIT. Use it, fork it, build on it.

## Maintainer

**Andie Kobbie** — solo founder in Cardiff, Wales. AFJ Cardiff, Cognitive Taxonomy Protocol, LAMPForge PDE. Building `.ailog` because his own DevTools AI sessions weren't exportable anymore.

📧 andiekobbie (gmail) · 🦋 [@andiekobbie](https://github.com/andiekobbie)
