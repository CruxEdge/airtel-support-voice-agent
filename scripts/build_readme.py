"""Rebuild README.md so the prompt and tool JSON always match the files."""
from pathlib import Path
R = Path(__file__).resolve().parent.parent
read = lambda p: (R / p).read_text(encoding="utf-8").strip()
tools = "\n\n".join(f"**{n}**\n\n```json\n{read(f'tools/{n}.json')}\n```" for n in ("verify_account", "check_outage", "run_line_test", "raise_ticket"))
(R / "README.md").write_text(read("scripts/README.template.md").replace("[[PROMPT]]", read("prompts/agent_prompt.md")).replace("[[TOOLS]]", tools) + "\n", encoding="utf-8")
