# Udemy Practice Test CSV Generator

[![skills.sh](https://skills.sh/b/Yash-Kavaiya/udemy-practice-test-skill)](https://skills.sh/Yash-Kavaiya/udemy-practice-test-skill)

> An agent skill that generates perfectly formatted Udemy Practice Test CSV files from any input source (text, webpage, PDF, URLs).

## What it does

This skill converts any source material into a bulk-uploadable CSV for Udemy Practice Tests. It produces:

- **Real exam-like questions** with proper difficulty distribution (30% easy, 50% medium, 20% hard)
- **10000% accurate answers** verified against source material
- **Detailed explanations** for every option (why correct/incorrect)
- **Multiple question types**: `multiple-choice` and `multi-select`
- **Proper CSV escaping** — ready for direct Udemy upload

## Install

### With skills CLI (skills.sh)
```bash
npx skills add Yash-Kavaiya/udemy-practice-test-skill
```

### With Claude Code
```bash
claude mcp add skills -- npx skills serve Yash-Kavaiya/udemy-practice-test-skill
```

### Manual
Copy `SKILL.md` to your agent's skills directory (e.g., `.claude/skills/` or `.cursor/rules/`).

## CSV Format

The generated CSV follows Udemy's official bulk upload template (17 columns):

```
Question, Question Type, Answer Option 1, Explanation 1, ..., Answer Option 6, Explanation 6, Correct Answers, Overall Explanation, Domain
```

## Features

- Accepts: raw text, PDFs, URLs, webpages as input
- Generates 15-200 questions based on source size
- Mix of multiple-choice (~70%) and multi-select (~30%)
- Scenario-based, troubleshooting, best-practice question styles
- Built-in validation (13 checks before delivery)
- Python script included for programmatic generation

## Supported Agents

- Claude Code
- Cursor
- Codex
- Windsurf
- Cline
- GitHub Copilot
- Hermes Agent
- Any agent supporting SKILL.md standard

## License

MIT
