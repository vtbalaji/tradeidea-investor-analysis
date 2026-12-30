# vibe-tradeidea

Ready-made skills for analysing Indian listed companies in Claude or ChatGPT, using [TradeIdea](https://tradeidea.co.in) data from exchange filings and earnings calls.

Ask in plain words:

> Full analysis of NRBBEARING

You get a report that says what the figures mean, not only what they are. It covers results by business, why profit moved, cash and debt, warning signs, management's targets tested against results, orders and expansion, people and audit, ownership, peers and valuation. See an example for [a large group](examples/RELIANCE.md), [a bank](examples/CUB.md) and [a manufacturer](examples/NRBBEARING.md).

Seven smaller skills answer one question each, such as how the latest results were or who is buying a share. Install only the ones you want.

## What you need

A free TradeIdea account. The skill holds the method, and your TradeIdea connection supplies the data.

1. Open **[tradeidea.co.in/mcp](https://tradeidea.co.in/mcp)** and choose **Sign Up Free**. If you already have an account, log in.
2. Generate your free API key.
3. Follow the steps on the same page to connect TradeIdea to Claude or ChatGPT.
4. Install a skill, as shown below, and ask your question.

**Never share your key**, and never paste it into a chat or a skill file.

## Install

**Claude (web or desktop)**

1. Download the zip for each skill you want from [dist](dist). Do not unzip it.
2. Upload each one as a custom skill. Claude's [skills help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) shows where, and which plans include it.

**Claude Code**

Copy the folders you want from `skills/` into `~/.claude/skills/`.

**ChatGPT**

Only the full company analysis has a ChatGPT version so far. Paste [chatgpt/company-analysis-instructions.md](chatgpt/company-analysis-instructions.md) into the Instructions box of the Custom GPT you connected to TradeIdea. Where your plan supports [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), you can try uploading the zip instead.

## Skills

| Skill | Ask |
|---|---|
| `tradeidea-company-analysis` | "Full analysis of CUB", "Any red flags in OLAELEC?", "Why did NRB Bearings' profit fall?" |
| `tradeidea-results-review` | "How were TCS results?", "Compare the latest results of HDFCBANK and ICICIBANK" |
| `tradeidea-who-is-buying` | "Who is buying EPL?", "Where is smart money moving in pharma?", "What does Rekha Jhunjhunwala own?" |
| `tradeidea-sector-view` | "Which sectors are doing well?", "How is healthcare doing?" |
| `tradeidea-growth-screener` | "Find fast-growing mid caps with rising foreign ownership" |
| `tradeidea-breakout-check` | "Is MEDANTA breaking out?", "Any breakouts in healthcare?" |
| `tradeidea-dividend-check` | "Is Coal India's dividend safe?", "Compare dividends of ITC and Coal India" |
| `tradeidea-results-calendar` | "Which companies report results this week?" |

### What they cannot do

- **Dividend check** covers companies you name, or a short list from one sector. It cannot rank the whole market by yield.
- **Breakout check** covers up to six companies, or the strongest performers in one sector. It cannot scan the whole market.
- **Results calendar** shows dates companies have announced. Many announce only a week or two ahead. It has no analyst estimates, so it cannot say who beat or missed.
- **Who is buying** gives a bullish or bearish signal for the change in institutional stakes. It describes ownership, not where the price will go.
- **Growth screener** compares one quarter with a year earlier. It does not show that such lists beat the market.
- None of them gives buy or sell calls, price targets or position sizes.

## Good to know

- A full analysis uses about 15 to 18 requests, with a pause or two, and the others about three to twelve. The free limit is 10 a minute and 1,000 a month, so analyse one company at a time. If the connection drops, wait a minute and ask it to continue.
- Prices are end of day. Results update as companies file.
- The full analysis also tries to open the company's latest earnings call transcript on the BSE website. If your app cannot open links, the report says so. You can attach the PDF yourself.
- AI can make mistakes. Check important figures against the company's filing.

## For maintainers

Edit the files in `skills/`, then check and repackage. The rules every small skill repeats live in `shared/rules.md`. Change them there and in each skill: the build stops if they differ.

```bash
python3 scripts/build.py
```

Add `--tools PATH/lib/mcp-tools.ts` to confirm that every tool named in a skill exists. Keep the ChatGPT instructions in step with the skill, and under 8,000 characters.

## Disclaimer

For research and education only. This is not investment advice, and nothing here is a recommendation to buy or sell. Do your own research or speak to a SEBI-registered adviser.
