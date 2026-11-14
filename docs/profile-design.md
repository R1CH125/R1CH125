# Profile design and maintenance

The profile uses a midnight-black and electric-blue identity with a projected
toroidal signal field as its signature graphic. Oversized sans-serif lettering
and an italic serif surname give the hero an editorial feel. Project artwork
uses the same surfaces, border, cyan accents, and spacing.

The README keeps all project descriptions, contribution statements, technology
lines, and links in selectable Markdown. It uses a single column and native
`picture` elements to choose artwork composed specifically for phone screens.
Panels carry their own dark backgrounds, so they work in either GitHub theme.

## Files and regeneration

- `README.md` contains the profile copy, navigation, and contact link.
- `assets/profile/` contains five desktop/mobile SVG pairs and the original
  crisis-dashboard PNG used to build the screenshot panels.
- `scripts/build_profile_assets.py` generates all ten SVGs. Run
  `python scripts/build_profile_assets.py` from the repository root.

The generator requires only Python's standard library. It performs no network
requests. Change palette constants, text, or geometry there, then regenerate.
SVGs use Arial/Helvetica and Georgia/Times fallbacks, explicit dimensions and
viewBoxes, and no scripts, external fonts, or remotely loaded image resources.
The screenshot is embedded as PNG data so the SVG works as a standalone image.
No stats service, refresh workflow, token, or deployment is required.

## Content evidence

The existing local README and public repositories were reviewed for this
redesign on November 14, 2026. Contribution statements are based on their
documentation, rather than inferred from a fork or repository ownership.

| Profile content | Evidence and scope |
| --- | --- |
| Richard Pham; Software Engineering student at San José State University | Existing profile README; [public profile](https://github.com/R1CH125). |
| Global Crisis Signal Agent: backend ingestion, processing, integration, and support for reasoning/scoring | [Personal role statement](https://github.com/R1CH125/GlobalCrisisSignalAgent#my-role), [architecture](https://github.com/R1CH125/GlobalCrisisSignalAgent/blob/main/docs/system-architecture.md), and inspected backend/frontend code. A collaborative hackathon prototype, published as a fork. |
| Configurable Nemotron inference and local fallback | [Reasoning implementation](https://github.com/R1CH125/GlobalCrisisSignalAgent/blob/main/backend/processing/reasoning.py). External inference requires configuration; no live inference or accuracy claim is made. |
| Original dashboard screenshot | [Source PNG](https://github.com/R1CH125/GlobalCrisisSignalAgent/blob/main/dashboard-overview.png), copied without alteration. Its counts and region are demo content, not portfolio impact metrics. |
| ThreadSafe: system architecture, API interactions, routing, key-management and authentication planning | [Architecture portfolio](https://github.com/R1CH125/threadsafe-architecture-portfolio), its security notes and diagrams, and [team repository](https://github.com/joshtnguyen/ThreadSafe). Architecture is distinguished from a security audit or verified cryptographic implementation. |
| RapidRelief: message-processing and classification data flow, integration planning | [Architecture portfolio](https://github.com/R1CH125/rapidrelief-architecture-portfolio), its data-flow documentation and diagram, and [team repository](https://github.com/ayyc808/PriorityMsgAI). FastAPI, React, RoBERTa, and scikit-learn are identified as team technologies. No model-training ownership or model-performance figures are claimed. |
| LinkedIn | Present in the original README and linked from the public GitHub profile. |

ThreadSafe and RapidRelief artwork is an original conceptual illustration of
documented design areas. It is not a screenshot, exhaustive topology, or a claim
that every proposed design was deployed.

## Preview and verification

Open `README.md` in VS Code and press **Ctrl+Shift+V** for Markdown Preview, or
**Ctrl+K V** to open it beside the source. Preview implementations may handle
`picture` differently; opening each SVG directly also lets you inspect the
desktop and mobile variants.

Local layout previews and research caches belong in the operating system's temp
directory, outside this repository. The preview is an approximation of GitHub's
layout; it does not change the profile sidebar, native contribution graph, or
visitor theme. The final GitHub profile still needs a visual check after the
user chooses to publish the changes.

The README was passed through GitHub's Markdown API, which retained the supported
picture markup and links. Headless Chrome previews were reviewed at an 830px
content width in light and dark themes, at 390px viewport width in both themes,
and at 320px in dark mode. All five displayed assets loaded in every layout;
there was no horizontal overflow or clipped SVG text. Local reference checks,
SVG XML/embedded-resource checks, and deterministic regeneration also passed.
The complete asset directory is approximately 1.4 MB, including the original
screenshot and the standalone embedded copies for each breakpoint.

All repository and documentation destinations in the README returned HTTP 200.
LinkedIn blocked automated access with HTTP 999; its destination is preserved
from the verified existing profile. No verified public email, résumé, portfolio,
or hosted application demo was available, so those destinations are omitted.
The crisis project links to local demo instructions instead. LikeHome was not
among the account's public repositories and was not used. Project applications
were inspected through code, documentation, and existing images, not executed.
