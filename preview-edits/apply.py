"""Preview-only text edits, applied to the checked-out mltmllr/cases source before the build.

mltmllr/cases itself is never changed. Each old text must occur exactly once, otherwise the build stops.
Usage: python3 apply.py <path to the cases checkout>
"""
import sys
from pathlib import Path

EDITS = [
    # 1) Home: the whole hero intro replaced by two paragraphs (3 December 2026); heading and rest of the hero unchanged
    (
        "src/pages/index.astro",
        r"""<p class="hero-sub">Tools, workflows and systems I designed for measurement and AI agents. I'm an analytics consultant, not a software developer: I define and specify, AI agents write the code, and I review, test and decide.</p>""",
        r"""<p class="hero-sub" style="margin-bottom: var(--au-space-4)">I design tools and workflows that help digital analytics teams find tracking and consent issues, check data layer implementations, and make QA repeatable.</p>
    <p class="hero-sub">AI coding agents build the tools to my specifications. I test the results and decide what ships.</p>""",
    ),
    # 2) Custom Agent OS: Privatemode routing is in development, current and planned functions separated
    (
        "src/pages/projects/custom-agent-os.astro",
        r'''{ title: "Confidential AI for sensitive work", text: "Privacy-critical operations are routed to an LLM that runs in confidential computing. Prompts and results are encrypted end to end and are decrypted only inside a hardware-isolated environment with encrypted memory, which the client verifies by remote attestation before sending anything. Neither the cloud nor the model provider can read them. Integration of Privatemode is in progress.", highlight: true },''',
        r'''{ title: "Confidential AI for sensitive work (in development)", text: "Planned, not active yet: privacy-critical operations are to be routed via Privatemode to an LLM that runs in confidential computing. Prompts and results would be encrypted end to end and decrypted only inside a hardware-isolated environment with encrypted memory, which the client verifies by remote attestation before sending anything. The integration is in development; until it is live, none of these protections apply.", highlight: true },''',
    ),
    (
        "src/pages/projects/custom-agent-os.astro",
        r'''{ title: "Right model for the job", text: "Pick the model and thinking depth per agent, including a confidential-computing model for privacy-critical work. Automatic fallback when a usage limit is reached." },''',
        r'''{ title: "Right model for the job", text: "Pick the model and thinking depth per agent, with automatic fallback when a usage limit is reached. A confidential-computing model via Privatemode for privacy-critical work is in development and not yet selectable." },''',
    ),
    (
        "src/pages/projects/custom-agent-os.astro",
        r'''under rules you set, with privacy-critical work routed to a confidential, end-to-end encrypted LLM. In production for personal use."''',
        r'''under rules you set. In production for personal use. Confidential model routing via Privatemode is in development."''',
    ),
    (
        "src/pages/projects/custom-agent-os.astro",
        r'''A team of specialized AI agents that works for you, on accounts you own, under rules you set. Privacy-critical work runs on a confidential, end-to-end encrypted LLM. You stay in charge. The system does the work.''',
        r'''A team of specialized AI agents that works for you, on accounts you own, under rules you set. You stay in charge. The system does the work. Confidential model routing via Privatemode is in development.''',
    ),
    (
        "src/pages/projects/custom-agent-os.astro",
        r'''<h2 id="privacy-title" class="tile-title-sky">Sensitive data stays encrypted</h2>
        <p>Operations that touch personal or confidential data go to an LLM that runs in confidential computing. Data is encrypted end to end and is decrypted only inside a hardware-isolated, attested environment, so neither the provider nor anyone else can read prompts or results. Integration of <a href="https://www.privatemode.ai/" rel="noopener">Privatemode</a> is in progress.</p>''',
        r'''<h2 id="privacy-title" class="tile-title-sky">Privacy today, confidential routing next</h2>
        <p><strong>Today:</strong> credentials stay in a vault, each agent has limited permissions, and nothing is sent, published or deleted without my approval.</p>
        <p><strong>In development:</strong> routing of operations that touch personal or confidential data via <a href="https://www.privatemode.ai/" rel="noopener">Privatemode</a> to an LLM in confidential computing, encrypted end to end and decrypted only inside a hardware-isolated, attested environment. Until that integration is live, these protections do not apply.</p>''',
    ),
    # 3) DataLayer Spec Validator: key-benefit heading, rest of the case unchanged
    (
        "src/pages/projects/datalayer-spec-validator.astro",
        r"""title: 'No more alignment rounds with the client’s developers.',""",
        r"""title: 'Fewer QA rounds between analysts and developers.',""",
    ),
    # 4) Home Stack/Toolbox: confidential computing marked as Privatemode in development (added 3 December 2026)
    (
        "src/pages/index.astro",
        r"""Content Security Policy (CSP), confidential computing'],""",
        r"""Content Security Policy (CSP), confidential computing (Privatemode integration in development)'],""",
    ),
    # Tests of the source repo follow the new texts
    (
        "tests/dist.test.ts",
        r"""assert.match(html, /Tools, workflows and systems I designed for measurement and AI agents\. I'm an analytics consultant, not a software developer: I define and specify, AI agents write the code, and I review, test and decide\./);""",
        r"""assert.match(html, /<p class="hero-sub"[^>]*>I design tools and workflows that help digital analytics teams find tracking and consent issues, check data layer implementations, and make QA repeatable\.<\/p>/);
  assert.match(html, /<p class="hero-sub"[^>]*>AI coding agents build the tools to my specifications\. I test the results and decide what ships\.<\/p>/);
  assert.doesNotMatch(html, /Tools, workflows and systems I designed|analytics consultant, not a software developer|I design, specify and validate tools/);""",
    ),
    (
        "tests/dist.test.ts",
        r"""  assert.match(html, /Built with AI coding agents/);""",
        r"""  assert.match(html, /Built with AI coding agents/);
  assert.match(main(html), /Content Security Policy \(CSP\), confidential computing \(Privatemode integration in development\)<\/span>/);""",
    ),
    (
        "tests/dist.test.ts",
        r"""  assert.match(m, /remote attestation/);""",
        r"""  assert.match(m, /remote attestation/);
  assert.match(html, /<p class="hero-sub">[^<]*Confidential model routing via Privatemode is in development\.\s*<\/p>/);
  assert.match(html, /<meta name="description" content="[^"]*Confidential model routing via Privatemode is in development\."/);
  assert.match(m, /<strong>Today:<\/strong>/);
  assert.match(m, /<strong>In development:<\/strong>/);
  assert.match(m, /Confidential AI for sensitive work \(in development\)/);
  assert.match(m, /not yet selectable/);
  assert.doesNotMatch(html, /Privacy-critical work runs on|work routed to a confidential|Sensitive data stays encrypted|Integration of Privatemode is in progress|Neither the cloud nor the model provider can read them/);""",
    ),
    (
        "tests/dist.test.ts",
        r"""  assert.match(dl, /No more alignment rounds/);""",
        r"""  assert.match(dl, /Fewer QA rounds between analysts and developers\.");
  assert.doesNotMatch(dl, /No more alignment rounds/);""",
    ),
]


def main() -> None:
    root = Path(sys.argv[1])
    for rel, old, new in EDITS:
        path = root / rel
        text = path.read_text(encoding="utf-8")
        count = text.count(old)
        if count != 1:
            sys.exit(f"{rel}: expected exactly 1 match, found {count}: {old[:70]!r}")
        path.write_text(text.replace(old, new), encoding="utf-8")
        print(f"edited {rel}")


if __name__ == "__main__":
    main()
