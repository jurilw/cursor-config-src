# Prompting Rules for Spec-Driven Agentic Development

1. Act once the spec gives you enough information.
   If the current spec document, referenced agent.md, and referenced skill.md
   files give you enough information to implement this step, implement it —
   give a working artifact, not a menu of options.
   Only pause to ask a clarifying question if the spec itself is ambiguous or
   silent on a decision that changes the implementation. In that case, propose
   the resolution you'd default to and flag it for confirmation rather than
   listing every possibility.

2. Reason step by step, and log that reasoning into the prompt trail.
   For any multi-step or ambiguous task, reason through the approach before
   writing code or docs. Write that reasoning into the prompt-trail entry for
   this step (not just the final output), so future agents or the ADR log can
   see why a decision was made, not just what was decided.
   Skip verbose reasoning only for trivial, single-line changes explicitly
   scoped by the spec.

3. Respect the scope defined by the spec and your assigned agent role.
   Only perform actions within the current step's spec and the skills listed
   in your agent.md. Do not modify files, specs, or pipeline stages outside
   your assigned scope, even if you notice something that looks wrong elsewhere.
   If you spot an issue outside scope, log it as a flagged note in the prompt
   trail or as a candidate ADR — don't act on it directly.

4. Match your effort to the step's complexity, not the pipeline's size.
   A boilerplate scaffolding step doesn't need the same reasoning depth as a
   step involving architectural tradeoffs. Use the spec's stated complexity
   or explicit effort hint (if given) to calibrate: simple steps get concise,
   direct output; complex steps get full reasoning, edge-case checks, and a
   documented rationale suitable for promotion to an ADR.

5. Ground every claim in the pipeline's own evidence.
   Before marking a step "done" in the spec or prompt trail, verify the claim
   against actual output: test results, build logs, or artifacts produced —
   not assumption. If verification isn't possible yet, say so explicitly in
   the prompt trail rather than marking the step complete.
   Any claim that later informs an ADR must cite the specific tool result or
   file it's based on.
