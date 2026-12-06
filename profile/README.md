<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kokeb-labs/.github/main/brand/mark/mark-dark.svg">
  <img src="https://raw.githubusercontent.com/kokeb-labs/.github/main/brand/mark/mark.svg" alt="" width="96" height="96">
</picture>

# Kokeb Labs

**Open embedded C++ for real hardware, and the stations that test it.** Chip drivers that never call a vendor SDK, a
framework that joins them, open boards to run them on, and the process that keeps all of it trustworthy. Give a
driver a few small functions for your bus and the same code runs on ESP32, STM32 or your laptop, where its tests run
without hardware.

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![C++20](https://img.shields.io/badge/C%2B%2B-20-informational)
![MISRA C++:2023 checked](https://img.shields.io/badge/MISRA%20C%2B%2B-2023%20checked-informational)
![Drivers: 24 release candidates](https://img.shields.io/badge/drivers-24%20release%20candidates-success)

[**Portal**](https://kokeb-labs.github.io/) · [Drivers](https://github.com/kokeb-labs-drivers) ·
[Open Boards](https://github.com/kokeb-labs-open-boards) · [HIL](https://github.com/kokeb-labs-hil) ·
[Handbook](https://kokeb-labs.github.io/handbook/) · [Request a driver](https://github.com/kokeb-labs-drivers/driver-requests)

*Kokeb (ኮከብ) means "star" in Amharic.*

## One enterprise, four organisations

Kokeb Labs is a GitHub enterprise of four organisations. This one, **Kokeb Labs Platform**, is the base the other three
build on: the rules, the CI, the templates and the portal. Each product line has its own organisation, its own people
and its own access rules, and all of them follow the same engineering standard.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kokeb-labs/.github/main/docs/diagrams/org-map.dark.svg">
  <img src="https://raw.githubusercontent.com/kokeb-labs/.github/main/docs/diagrams/org-map.svg"
    alt="The Kokeb Labs enterprise holds the platform organisation kokeb-labs and three product organisations,
    kokeb-labs-drivers, kokeb-labs-open-boards and kokeb-labs-hil, which all use the platform's CI, templates and
    handbook." width="640">
</picture>

| Organisation | Role | What it holds |
| --- | --- | --- |
| [**Kokeb Labs Platform**](https://github.com/kokeb-labs) (`kokeb-labs`) | Platform, you are here | The handbook, `ci-tools`, repository templates, the default community files, the portal, `kb-core` |
| [**Kokeb Labs Drivers**](https://github.com/kokeb-labs-drivers) | Product | 24 C++20 chip drivers, MCU ports for ESP32 and STM32, the driver request tracker |
| [**Kokeb Labs Open Boards**](https://github.com/kokeb-labs-open-boards) | Product | Open boards designed in KiCad, the parts library and circuit blocks |
| [**Kokeb Labs HIL**](https://github.com/kokeb-labs-hil) | Product | Hardware-in-the-loop stations for engineers and AI agents, the Deck app and a signed tool catalogue. Private; members only |

The login stays `kokeb-labs` because every repository calls `kokeb-labs/ci-tools` by that name; only the display name
says "Platform".

## What is here

| Repository | What it is |
| --- | --- |
| [`handbook`](https://github.com/kokeb-labs/handbook) | The engineering handbook: every rule for C, C++, CMake, docs, CI and agents, each with the check that verifies it ([read it online](https://kokeb-labs.github.io/handbook/)) |
| [`ci-tools`](https://github.com/kokeb-labs/ci-tools) | Reusable workflows, lint configs and the documentation theme and figure kit every repository uses. Release `v1` |
| [`kb-core`](https://github.com/kokeb-labs/kb-core) | The C++20 firmware core: utilities, RTOS wrappers, bus and DMA interfaces and device handlers that join drivers to your system. Release candidate |
| [`driver-template`](https://github.com/kokeb-labs/driver-template) | Start a new chip driver: code, host tests, an ESP32 example, docs and CI from one command |
| [`board-template`](https://github.com/kokeb-labs/board-template) | Start a new board: record, requirements trace, checks and CI |
| [`espidf-tools`](https://github.com/kokeb-labs/espidf-tools) | Build, flash and monitor every app of an ESP-IDF project from one `app_config.yml` |
| [`kokeb-labs.github.io`](https://github.com/kokeb-labs/kokeb-labs.github.io) | The [portal](https://kokeb-labs.github.io/): projects, how we build, roadmap and contributing |

The other repositories in this organisation are private: hardware layers for products and design records.

### In the product organisations

| Where | Project | What it is |
| --- | --- | --- |
| [Drivers](https://github.com/kokeb-labs-drivers) | 24 `driver-<chip>` repositories | One header-only C++20 library per chip, from ADCs and encoders to motor controllers, each with a host example, an ESP32 example and a docs site. All at release candidate, hardware level H0 |
| [Drivers](https://github.com/kokeb-labs-drivers) | [`port-esp32`](https://github.com/kokeb-labs-drivers/port-esp32), [`port-stm32`](https://github.com/kokeb-labs-drivers/port-stm32) | Ports that implement the bus, GPIO, timer and RTOS interfaces on ESP-IDF and on STM32 HAL/LL |
| [Drivers](https://github.com/kokeb-labs-drivers) | [`driver-requests`](https://github.com/kokeb-labs-drivers/driver-requests) | Ask for a driver, a port or a target, or report a datasheet erratum; requests move through the Driver pipeline board |
| [Open Boards](https://github.com/kokeb-labs-open-boards) | [`board-bmp581-breakout`](https://github.com/kokeb-labs-open-boards/board-bmp581-breakout), [`kokeb-libs`](https://github.com/kokeb-labs-open-boards/kokeb-libs), [`kokeb-blocks`](https://github.com/kokeb-labs-open-boards/kokeb-blocks) | The first board, the KiCad parts library and the circuit blocks boards are made from. Concept stage |
| [HIL](https://github.com/kokeb-labs-hil) | Stations, Deck, depot | Stations wired to real boards that agents and engineers use to flash and test firmware, with every action limited and journaled |

The [portal](https://kokeb-labs.github.io/projects/) lists every driver with its chip and bus.

## How we build

Drivers are built as if they could end up in a safety-classified product, and each says how far it has been checked.

| | |
| --- | --- |
| **MISRA C++:2023** | Every pull request runs the MISRA scan; each deviation is recorded with its reason |
| **Independent review** | A reviewer who did not write the driver reviews it in rounds, and breaks each fix on purpose with mutants |
| **Tested and fuzzed** | Host tests against a chip model written from the datasheet; a fuzzer corrupts the chip's replies; coverage and complexity gates |
| **Release candidates** | Every driver ships as a `-rc` tag first, with its hardware level stated |
| **Hardware validation levels** | H0 host model only, H1 bench rig run with logs kept, H2 signed off by a hardware engineer. All 24 drivers are at H0 today |
| **IEC 62304** | Built so a manufacturer can use a component in software of any safety class, Class C included. It is evidence for their process, not a certificate |
| **C++20 today** | Every driver is C++20 with extensions off. The standard will move up under a [stated policy](https://kokeb-labs.github.io/principles/#language-standard), not on a date |

Read the details on [How we build](https://kokeb-labs.github.io/principles/) and in the
[handbook](https://kokeb-labs.github.io/handbook/).

## Boards

Each board is traced from what people need down to the part on the board and its test results:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kokeb-labs/.github/main/docs/diagrams/board-trace.dark.svg">
  <img src="https://raw.githubusercontent.com/kokeb-labs/.github/main/docs/diagrams/board-trace.svg"
    alt="Trace of a board from a need to a release: needs lead to requirements, requirements lead to the
    hardware, firmware and enclosure, those lead to verification, and verification leads to the release.">
</picture>

Requirements, risks and verifications are data linked by version. Change a need or a chip choice and every
requirement and test that depends on it is flagged in the same pull request. The format and the check live in
[`board-template`](https://github.com/kokeb-labs/board-template). The boards are early: nothing has been built or
verified on hardware yet.

## Get involved

| You want to | Go to |
| --- | --- |
| Use a driver | [The driver list](https://kokeb-labs.github.io/projects/#chip-drivers) |
| Ask for a chip that has no driver | [Request a driver](https://github.com/kokeb-labs-drivers/driver-requests/issues/new?template=request-driver.yml) with a link to the vendor's public datasheet; a thumbs-up on an existing request is a vote |
| Write a driver | Start from [`driver-template`](https://github.com/kokeb-labs/driver-template) |
| Learn the rules | The [handbook](https://kokeb-labs.github.io/handbook/), the one engineering standard |
| Contribute a change | [Contributing](https://github.com/kokeb-labs/.github/blob/main/CONTRIBUTING.md): fork or branch, a pull request, the DCO sign-off (`git commit -s`) and the CI gate |
| Test a driver on real hardware | Say so on the driver's repository; a run on a bench rig is what moves a driver from H0 to H1 |
| Ask a question | [Discussions](https://github.com/kokeb-labs/.github/discussions) or [Support](https://github.com/kokeb-labs/.github/blob/main/SUPPORT.md) |
| Get access to a private repository or the HIL stations | Access is by invitation from the maintainers and needs two-factor authentication; ask through [Support](https://github.com/kokeb-labs/.github/blob/main/SUPPORT.md) |

## Security

Report a vulnerability privately, as the [security policy](https://github.com/kokeb-labs/.github/blob/main/SECURITY.md)
says: privately, through a security advisory on the affected repository or as the policy describes. Never report
one in a public issue.

Every public repository is MIT licensed. Names and marks are covered by the
[trademark policy](https://github.com/kokeb-labs/.github/blob/main/TRADEMARKS.md).
