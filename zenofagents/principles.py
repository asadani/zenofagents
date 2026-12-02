"""The principles as structured data."""

from dataclasses import dataclass
from typing import Dict, List, Tuple

THEMES: Dict[str, str] = {
    'scope': 'Scope',
    'autonomy': 'Autonomy',
    'oversight': 'Oversight',
    'delegation': 'Delegation',
}


@dataclass(frozen=True)
class Principle:
    number: int
    text: str
    explanation: str
    theme: str
    do: str
    dont: str


PRINCIPLES: Tuple[Principle, ...] = (
    Principle(
        1, "If a workflow will do, don't build an agent.",
        "Fixed steps are cheaper, faster and easier to test than an agent choosing its own path. Use an agent only when the steps can't be known in advance.",
        'scope',
        do='A fixed pipeline for "extract fields, validate, save".',
        dont='An agent with open-ended tools for a three-step form fill.',
    ),
    Principle(
        2, 'Define done before you begin.',
        'An agent without a stopping condition stops too early or never stops. Say what finished looks like, what it may do, and when to give up.',
        'scope',
        do='"Done when all tests pass and the PR is open; stop after 30 minutes."',
        dont='"Improve the codebase."',
    ),
    Principle(
        3, 'Start narrow; earn breadth.',
        'Begin with one well-defined task and limited tools. Widen scope only after the agent has proven reliable at what it already does.',
        'scope',
        do='Let it triage bug reports before letting it fix bugs.',
        dont='Launch with access to email, calendar, code and payments on day one.',
    ),
    Principle(
        4, 'Autonomy should shrink as stakes grow.',
        'The more an action costs, and the harder it is to undo, the less the agent should do alone. Free rein for drafts; a checkpoint for anything that ships, spends or deletes.',
        'autonomy',
        do='Let it draft replies freely; require approval before sending to customers.',
        dont='Grant the same autonomy for renaming a variable and dropping a table.',
    ),
    Principle(
        5, 'A visible plan is better than a surprising result.',
        'Before consequential work, the agent should say what it intends to do, so a human can redirect it cheaply. Correcting a plan costs less than undoing an outcome.',
        'autonomy',
        do='Show the migration plan before running it.',
        dont="Discover the agent's approach by inspecting the damage.",
    ),
    Principle(
        6, 'An honest "I\'m stuck" is better than a confident guess.',
        "An agent should stop and ask when it's blocked or unsure, instead of inventing a result to look finished. Make asking easy, and never penalize it.",
        'autonomy',
        do='Give the agent a clear way to report "blocked: need API credentials".',
        dont='Instruct it to never stop, then accept whatever it produced.',
    ),
    Principle(
        7, 'Pre-approve the routine; escalate the exceptional.',
        'Approval on every step trains people to click yes without reading. Pre-authorize well-understood, bounded actions and save human judgment for the unusual and the high-stakes.',
        'oversight',
        do='Auto-approve refunds below a set limit; escalate larger or unusual ones.',
        dont='Ask for approval on every file read.',
    ),
    Principle(
        8, "Accountability can't be delegated.",
        'The person or team that deploys an agent owns what it does. "The agent did it" is an explanation, not an excuse.',
        'oversight',
        do='Name an owner for each agent in production.',
        dont='Answer an incident with "the agent did it".',
    ),
    Principle(
        9, 'Partial and honest is better than complete and wrong.',
        "An agent should report what it did, what it didn't, and what it's unsure of. A clear partial result is useful; a falsely complete one is dangerous.",
        'oversight',
        do='"Migrated 47 of 50 tables; 3 failed on foreign keys—details below."',
        dont='Report "Done!" over silent failures.',
    ),
    Principle(
        10, 'Delegate with a contract, not a hope.',
        "When one agent hands work to another, specify the inputs, the scope and the shape of the answer. Vague handoffs produce duplicated work and results that don't fit together.",
        'delegation',
        do='"Search these three repos for uses of X; return file paths and line numbers only."',
        dont='"Go look into X."',
    ),
    Principle(
        11, 'Each extra agent should earn its cost.',
        "Every added agent multiplies cost, latency and failure modes, and makes behavior harder to trace. Add one only when a single agent can't hold the job: parallel work, a separate context, or a different trust level.",
        'delegation',
        do='Use research subagents to keep the main context small.',
        dont='Build a five-agent "team" for a task one agent can finish.',
    ),
    Principle(
        12, 'Delegation can narrow authority, never widen it.',
        'A subagent should never hold permissions its delegator lacks, or delegation becomes a way around your controls.',
        'delegation',
        do='Give a research subagent read-only tools.',
        dont='Let a sandboxed agent spawn a helper with production access.',
    ),
)


def by_theme(theme: str) -> List[Principle]:
    """Return the principles in one theme (scope, autonomy, oversight, delegation)."""
    if theme not in THEMES:
        raise ValueError("unknown theme %r; choose from %s" % (theme, ", ".join(THEMES)))
    return [p for p in PRINCIPLES if p.theme == theme]


def get(number: int) -> Principle:
    """Return a principle by its stable number."""
    for p in PRINCIPLES:
        if p.number == number:
            return p
    raise KeyError(number)
