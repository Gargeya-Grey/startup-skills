# bartlett

Personal study notes distilled from *The Diary of a CEO: The 33 Laws of Business and Life* (Steven Bartlett, 2023). Paraphrased summaries and application checks only, not the book's text. Buy the book for the full argument and stories.

## Skills

| Skill | Invocation | Covers |
|---|---|---|
| `laws` | You type `/bartlett:laws` | Index: all 33 laws in one line each, plus a task-to-laws map |
| `laws-self` | Model or you | Pillar I, Laws 1-9: founder growth, belief, habit, health |
| `laws-story` | Model or you | Pillar II, Laws 10-18: marketing, positioning, pricing, copy, first impressions |
| `laws-philosophy` | Model or you | Pillar III, Laws 19-27: kaizen, experiments, risk, discipline |
| `laws-team` | Model or you | Pillar IV, Laws 28-32: hiring, culture, motivation, leadership |

Cost: only the four pillar descriptions sit in context each session. A pillar body loads when its skill fires.

Law 33 ("Learning never ends") has no text in the book; it points to a website. It is not distilled.

## Load it

Test for one session:

```bash
claude --plugin-dir ./bartlett
```

For every session, add the folder to a local marketplace and install it, or copy the four `laws-*` folders and `laws` into `~/.claude/skills/`.
