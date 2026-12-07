# Implementations

Harness-specific onboarding maps the shared [CORA Bootstrap](../SETUP.md) workflow onto native features. Each implementation provides a short starter prompt, setup instructions, role and governance mapping, limitations, migration guidance and verification steps.

| Harness | Guide | Status |
| --- | --- | --- |
| Grok Bot | [Grok Bot implementation](harnesses/grokbot/README.md) | Documentation-backed proposal; live pilot pending |
| Other or unknown | [Generic implementation](harnesses/generic.md) | Illustrative; adapt to actual capabilities |

Implementation status must distinguish documented features, observed behavior and verified deployment results. No particular model, tracker, storage provider or communication service is required. Native controls and local governance cannot be weakened by this guidance.

To add a harness guide, follow [implementation requirements and the shared Definition of Done](implementation-requirements.md). Every installation also uses the predefined [workspace bootstrap acceptance receipt](../resources/templates/bootstrap-receipt.md). Do not duplicate universal conventions; link to the relevant source and explain native differences.
