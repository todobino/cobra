# Install or adopt COBRA

COBRA is a framework and reference collection, not a runtime. A skill installation gives a compatible agent a discoverable onboarding procedure; it does not establish a charter, create agents, schedule routines, change permissions or enroll anyone in feedback.

## Option 1: one-message onboarding (no terminal)

Use the starter prompt in [README.md](README.md) or the applicable [implementation guide](implementations/README.md).

## Option 2: install the portable bootstrap skill

For harnesses supported by the open [Agent Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md), run from the intended project:

```sh
npx skills add Stickbuilt-Labs/cobra --skill cobra-bootstrap
```

The CLI requires its documented Node.js environment. Review the CLI package and source before execution; select only the intended agent and project scope. Do not use automatic confirmation or install every skill by default. The command uses a third-party installer with its own network requests and telemetry settings; see its [documentation](https://github.com/vercel-labs/skills#telemetry). COBRA feedback remains off regardless of installer telemetry settings.

For reproducibility, replace the repository source with a reviewed release tag or full commit using the documented `owner/repo@revision` syntax and pin the CLI version according to your deployment policy. The unpinned command above follows the current public branch. A harness with native skill import can instead install [skills/cobra-bootstrap](skills/cobra-bootstrap/SKILL.md) according to its own documented procedure.

After installation, ask the agent: **Use the cobra-bootstrap skill to guide me through adopting COBRA.** Follow the same approval and verification steps as the prompt-only path. Skill discovery and actual execution vary by harness; if unsupported, use the prompt.

This command follows the installer documentation; end-to-end COBRA skill installation has not yet been live-tested across harnesses.

## Option 3: retrieve the reference repository

```sh
git clone https://github.com/Stickbuilt-Labs/cobra.git
```

This creates a local reference checkout. Review and pin the intended revision, then ask the agent to read its README.md and SETUP.md. Keep private workspace governance and records outside a public checkout. Do not copy every document into persistent agent context.

## Updates and removal

Review upstream changes before adoption. Updating or removing the skill or checkout does not automatically amend a charter, alter any running routines or remove local governance. Use the native skill manager or remove the reviewed reference checkout when no longer needed. Independently disable any locally approved feedback routine or other integration you no longer want.

## Existing CORA installations

Review [migration](MIGRATION.md). The preferred skill is now `cobra-bootstrap`; the old `cora-bootstrap` entry point remains a compatibility reference. The canonical repository is now `Stickbuilt-Labs/cobra`; use the current URL in new installations. Do not automatically enable new agents, tools or feedback during an upgrade.
