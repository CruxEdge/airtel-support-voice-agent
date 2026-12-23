"""Rebuild README.md and the submission folder so they always match the source files."""
import shutil
from pathlib import Path
R = Path(__file__).resolve().parent.parent
read = lambda p: (R / p).read_text(encoding="utf-8").strip()
tools = "\n\n".join(f"**{n}**\n\n```json\n{read(f'tools/{n}.json')}\n```" for n in ("verify_account", "check_outage", "run_line_test", "raise_ticket"))
(R / "README.md").write_text(read("scripts/README.template.md").replace("[[PROMPT]]", read("prompts/agent_prompt.md")).replace("[[TOOLS]]", tools) + "\n", encoding="utf-8")

# The submission form asks for one folder with the prompt, tool JSON and test log.
OUT = R / "submission"
shutil.rmtree(OUT, ignore_errors=True)
(OUT / "tools").mkdir(parents=True)
for src in ("prompts/agent_prompt.md", "evals/test_log.md", "evals/eval_set.md"):
    shutil.copy(R / src, OUT)
for src in sorted((R / "tools").iterdir()):
    shutil.copy(src, OUT / "tools")
links = "**In this folder:** [Prompt](agent_prompt.md) · [Tool JSON](tools) · [Test log](test_log.md) · [Eval set](eval_set.md)"
page = read("docs/ONE_PAGER.md").replace("(../evals/test_log.md)", "(test_log.md)")
title, rest = page.split("\n", 1)
(OUT / "README.md").write_text(f"{title}\n\n{links}\n{rest}\n", encoding="utf-8")
