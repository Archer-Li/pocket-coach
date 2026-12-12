# Pocket Coach

**English** · [简体中文](README.zh-CN.md) · [中文 Prompt](dist/coach.zh-CN.txt)

## One prompt. A personal AI fitness coach for everyone.

By [@Archer-Li](https://github.com/Archer-Li)

Tell your AI what you ate, how much time you have to train, or what changed on the scale. Pocket Coach helps you log meals, fit workouts into your schedule and spot trends over time.

Pocket Coach is free. If your AI app's free tier covers your usage, there's no extra cost. Model usage, subscriptions and connected tools may cost extra.

[Try the English demo](https://archer-li.github.io/pocket-coach/en.html) · [Copy the English prompt](dist/coach.en.txt) · [Download the offline page](dist/SheetCoach.en.html)

## Get started

1. Open the [full English prompt](dist/coach.en.txt), copy the entire file and paste it into an AI chat that accepts long messages. If you use project instructions, start a new chat and send “Start setup.” An assistant with GitHub access can also use the [short installer](INSTALL.en.txt) to fetch a pinned copy.
2. Share your height, weight and goal. Choose fat loss, muscle gain, maintenance or tracking only. Pocket Coach can calculate BMI when both measurements are available. Skip any details you're not ready to share.
3. Choose where your records go, then describe your first meal or workout.

For example, you could start with this fictional profile.

> I'm 5'9" and 165 lb. I want to build strength. I'm in the Chicago time zone. Let's keep my records in this chat for now.

## Try a conversation

| You say | What Pocket Coach does |
| --- | --- |
| “I ate about three quarters of a bowl of chicken noodles.” | Estimates calories and macros, including a range for portion uncertainty. |
| “Actually, I only ate half.” | Revises the same entry and recalculates the estimate. |
| “How many calories would a smoothie add?” | Estimates the smoothie without logging it. |
| “I have 20 minutes and two dumbbells. What can I do?” | Suggests a workout that fits the time and equipment. |
| “How has my weight changed this month?” | Reviews comparable readings, flags missing days and looks at trends. |

## Choose where to keep your records

| Option | How it works |
| --- | --- |
| Current chat | Start immediately. Ask for a copyable export before moving to a new chat. |
| Google Sheets | Connect Drive or Sheets in your AI app, then select a spreadsheet or authorize a new one. Drive access alone may be read-only. Pocket Coach checks permissions and reads back saved entries. |
| Local JSON file | If your AI can read and write files, choose a file you control. Bring the latest copy to your next chat or device. |
| Platform memory | With your consent, supported apps can remember selected goals or preferences. Keep detailed entries in one of the other options. |

Ask where an entry was saved at any time. If a write fails, the assistant should say so and offer a copyable record. Keep your existing file or spreadsheet when changing languages. Both prompts use the same fields, units and formulas. Reconnect the same log and verify its structure before writing.

Nutrition and device estimates vary. Pocket Coach offers general fitness guidance for adults. It cannot diagnose a medical condition.

## Build and test

English modules live in `prompts/en/`. Chinese modules live in `prompts/`. The build shares the spreadsheet schema and formulas between languages and generates standalone prompts and pages.

```sh
python scripts/build.py
python scripts/build.py --check
python -m unittest discover -s tests
```

More documentation in Chinese: [Spreadsheet schema](docs/schema.md) · [Privacy and permissions](docs/privacy.md) · [Test scenarios](tests/scenarios.md)

## License and attribution

The prompts, documentation and page copy are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may share and adapt them, including commercially. When sharing, credit the author, link to the source and license, and indicate any changes. You do not need to display attribution in each private chat.

> [Pocket Coach](https://github.com/Archer-Li/pocket-coach) by [@Archer-Li](https://github.com/Archer-Li) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The build scripts, tests and website code use the MIT license. See [LICENSE](LICENSE).
