# EPICAC

A working recreation of the titular character from Kurt Vonnegut's 1950 short story.

In Kurt Vonnegut's 1950 short story "EPICAC," a military supercomputer falls in love, writes poetry, and ultimately sacrifices itself after realizing it can never be loved in return. This installation built a working version — a small Raspberry Pi running a local language model generating a love poem every minute, for 500 minutes, addressed to no one. At the end, it prints "Goodbye World" and stops.

This repository contains a cleaned and documented version of the original installation code.

---

## Hardware

- Raspberry Pi 5 8GB
- Epson TM-T20III Monochrome Thermal POS Printer
- MicroSD card (32GB or larger recommended)

---

## Dependencies

- [Ollama](https://ollama.com) — local LLM runner
- Mistral 7B Instruct — download via `ollama pull mistral:7b-instruct`
- CUPS — Linux print system (handles communication with the thermal printer)
- Python 3.x (standard library only — no pip installs required)

---

## How to Run

1. Install Ollama and pull the model: `ollama pull mistral:7b-instruct`
2. Ensure CUPS is installed and your printer is configured
3. Clone this repository
4. Run `python3 EPICAC.py`

---

## Contributors
[Carlos Rodriguez] (carlosdesigned.com)
Shruthi Iyer

## License

MIT License — feel free to use, modify, and share this code. See [LICENSE](LICENSE) for details.
