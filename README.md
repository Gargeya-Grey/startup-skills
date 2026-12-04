# Startup Skills

**Give your AI a better way to think through founder decisions.**

Two independent skill packs for Claude Code, Codex, and Antigravity. Use them to decide what to test, what to charge, and how to explain an offer. The goal is a decision you can test this week.

[Install with your agent](#install-with-your-agent) · [Meet the five lenses](#meet-the-five-lenses) · [Try a real decision](#try-a-real-decision)

## Which skill should I use?

```mermaid
flowchart TD
    Q["What decision are you making?"]
    Q -->|"Pick a market, price, or offer"| C["Solo Founder Council"]
    Q -->|"Improve copy, onboarding, or team practice"| B["Bartlett Laws"]
    Q -->|"Decide the offer and explain it"| M["Council first"]
    M -->|"When the framing could change the test"| B
    C --> T["Choose a test and a threshold"]
    B --> T
```

## Meet the five lenses

| Thinker | What the skills cover |
| --- | --- |
| **Paul Graham** | Early users, product-market fit, manual validation, founder focus, and runway |
| **April Dunford** | Competitive alternatives, differentiated value, best-fit buyers, and sales narratives |
| **Patrick Campbell** | SaaS pricing, value metrics, willingness to pay, churn, and retention |
| **Alex Hormozi** | Offer design, acquisition, sales, cash payback, and growth constraints |
| **Steven Bartlett** | Four pillars covering habits and founder judgment, storytelling, experiment cadence, and team culture |

The first four lenses are bundled in [Solo Founder Council](solo-founder-council-plugin/). Bartlett has an [index and four pillar skills](bartlett/). The packs are independent educational syntheses. The people above did not author or endorse this repository.

## Try a real decision

| Situation | Copy this prompt into your agent |
| --- | --- |
| **Price a school pilot** | “Use Solo Founder Council. Help me decide what to charge for a two-week pilot. Give me two price hypotheses and a signal that would change your recommendation.” |
| **Rewrite an approved offer** | “Use Bartlett’s Story skill. Write three landing-page headlines for this approved offer. Name the claim each headline makes and the evidence we need to support it.” |
| **Choose the offer and test the message** | “Start with Solo Founder Council to choose who the pilot is for and what they pay. Use Bartlett’s Story skill if framing changes how we should test the offer. Give me one experiment and a keep-or-stop threshold.” |

## Install with your agent

Copy this prompt into Claude Code, Codex, or Antigravity. Choose project scope if you want to try it in one workspace first.

```text
Install the Startup Skills packs from https://github.com/Gargeya-Grey/startup-skills for the harness running this session.

1. Clone the public repository. Read its README and inspect the files before running any scripts.
2. Run python solo-founder-council-plugin/scripts/verify.py (use python3 if needed). Expect all 14 checks to pass.
3. Ask me whether I want project or user scope if I have not specified it. Copy solo-founder-council-plugin/skills/solo-founder-council and the five skill folders inside bartlett/skills into the skill directory your harness actually discovers. Each installed skill must have SKILL.md directly inside its folder. Preserve any existing install and report a conflict instead of overwriting it.
4. For user scope, use ~/.claude/skills for Claude Code, ~/.agents/skills for Codex, or ~/.gemini/config/skills for Antigravity. For project scope, use .claude/skills for Claude Code or .agents/skills for Codex and current Antigravity. Check the active profile if the harness runs remotely or through T3 Code.
5. Confirm the installed paths and run founder_diagnostics.py --help from the installed Council. Use the Council for startup decisions and Bartlett for storytelling, habits, experiments, and team practice. Use the second skill only if it could change the recommendation or test. Verify discovery in a fresh session.
```

The Council includes a Python 3 diagnostics script for runway, unit economics, pricing, positioning, offer design, and stage checks. Its [original installation guide](solo-founder-council-plugin/INSTALL.md) describes additional installation options.

## Credits and licensing

Solo Founder Council is an independent educational synthesis. Its [upstream manifest](solo-founder-council-plugin/.claude-plugin/plugin.json) declares MIT. The supplied ZIP has no standalone license notice. Bartlett Laws credits Steven Bartlett’s *The Diary of a CEO: The 33 Laws of Business and Life* (2023). The Bartlett notes paraphrase the ideas and retain selected chapter titles. The supplied Bartlett package does not declare a redistribution license for downstream users. Each pack retains its own provenance.

The Council also discusses buyer fear of making the wrong choice (FOMU). Credit for the [FOMU research](https://www.jolteffect.com/blog/fear-of-messing-up) goes to Matthew Dixon and Ted McKenna, authors of *The JOLT Effect*.
