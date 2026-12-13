# China Supplier Verification Checklist

A free, bilingual (English / 中文) checklist and report template for overseas
buyers who want to verify a Chinese supplier before paying — on 1688, Alibaba,
or anywhere else.

海外买家付款前核查中国供应商的免费双语清单与报告模板（适用于 1688、阿里巴巴国际站等）。

## Why this exists

Every week, buyers on Reddit and elsewhere ask the same question: "How do I
know this Chinese supplier is real?" The honest answer is that most of the
evidence lives in Chinese-language public records — business registration,
court judgments, enforcement and dishonesty listings — that overseas buyers
cannot easily read or even access.

This project collects that process into a repeatable checklist:

1. **Identity** — Does the company exist? Is the business license real and current?
2. **People** — Is the person you're chatting with actually from that company?
3. **Factory or trader** — Are they the manufacturer, or a middleman?
4. **Payment safety** — Does the bank account name match the company name?
5. **Risk records** — Litigation, enforcement （被执行）, dishonesty （失信） listings.

## What's inside

- `checklist.md` — the full step-by-step checklist (EN + 中文）
- `report-template.md` — a fill-in verification report template
- `check.py` — a small CLI that generates a blank report and scores risk flags

## Quick start

```bash
python3 check.py --company "Example Trading Co., Ltd." --out report.md
```

Then work through the checklist and fill in the report.

## Contributing

Corrections, translations, and new checks are welcome. If you verified a
supplier and found a red flag we don't cover, open an issue.

## License

MIT
