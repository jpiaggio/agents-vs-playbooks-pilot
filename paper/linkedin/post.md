Do AI coding agents need sub-agents?

Two popular ways to make a coding agent better:
→ split the work across an orchestrator and specialised sub-agents
→ give one agent good written guidance (an AGENTS.md file and task playbooks)

I tested both in a controlled experiment on GitHub Copilot CLI: same model, same tools, same limits, only the structure changed. 64 runs on a real 100k-line Java codebase (Apache Commons Lang), covering a bug fix, a feature, a refactoring and test generation, all graded by hidden tests.

What I found:
• Every configuration solved every task: 64 out of 64.
• Sub-agents used about 3× the compute and took more than twice as long.
• That overhead grew with the task: 1.3× on a one-line fix, 3.8× on a new feature.
• Playbooks cost almost nothing extra, but the agent ran the tests about twice as often.

My takeaway: start with one agent and good playbooks. Add sub-agents when the work is big and parallel enough to pay for the hand-offs.

It's a pilot. The tasks were within reach of a single agent, so it can't yet say whether either approach helps on harder problems. That's the next round.

Paper, data and code are open: https://github.com/jpiaggio/agents-vs-playbooks-pilot

What has your experience been with multi-agent setups?

#AIagents #SoftwareEngineering #GitHubCopilot #LLM
