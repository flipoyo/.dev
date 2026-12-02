#!/usr/bin/env bash
# pixi run agentic --help : the owner commands of this project (SpecTree section 8).
# pixi run agentic --check : fails when this list and the session orders of CLAUDE.md disagree.
set -u
root="$(cd "$(dirname "$0")/../../../.." && pwd)"
claude="$root/.agent/.local/.claude/CLAUDE.md"

# command as typed | what it does | defined in | heading words in CLAUDE.md
commands=(
  'implement <ticket>|a worker implements the ticket, an orchestrator quotes it and makes the release call|AgentConduct §4.1|When the owner says `implement <ticket>`'
  'update agent|pulls the shared mounts that moved and re-derives the project level from them|SpecTree §7|When the owner says `update agent`'
  'transfer ticket|carries the tickets of DevTickets/dependencies/ to the Operating Spaces they name|AgentConduct §4.4|When the owner says `transfer ticket`'
  'write DevPlanTicket <object>|writes a plan cut into lanes for parallel workers, and archives the object it came from|TICKETLIFECYCLE §9.1|When the owner says `write DevPlanTicket <object>`'
  'plan <goal>|writes the roadmap of a goal for people holding ORX and DEV1, DEV2, ...|TICKETLIFECYCLE §9.2|When the owner says `plan <goal>`'
)

case "${1:---help}" in
  --help|-h)
    echo "Owner commands of CaWaQS (the agent obeys them; the orders are in CLAUDE.md):"
    for c in "${commands[@]}"; do
      IFS='|' read -r cmd does def _ <<<"$c"
      printf '  %-30s %s (%s)\n' "$cmd" "$does" "$def"
    done ;;
  --check)
    bad=0
    for c in "${commands[@]}"; do
      IFS='|' read -r cmd _ _ head <<<"$c"
      if ! grep -qF -- "## $head" "$claude"; then echo "missing in CLAUDE.md: $head"; bad=1; fi
    done
    # the reverse: every "When the owner says" section is in the list (CORR is a form of implement)
    while IFS= read -r line; do
      h="${line#\#\# }"
      found=0
      for c in "${commands[@]}"; do IFS='|' read -r _ _ _ head <<<"$c"; [ "$h" = "$head" ] && found=1; done
      case "$h" in *'CORR: @agent-dev'*) found=1;; esac
      [ $found = 1 ] || { echo "not in the list: $h"; bad=1; }
    done < <(grep '^## When the owner says' "$claude")
    [ $bad = 0 ] && echo "agentic: list and orders agree" ; exit $bad ;;
  *) echo "usage: pixi run agentic [--help|--check]"; exit 2 ;;
esac
