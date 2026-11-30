# For agents (Claude Code, Codex, Cursor, Copilot…)

This repo is a playground with a six-step tutorial: 3–4 M-parameter language models on an ESP32-S3 that writes programs, reads
a thermometer, shows an attention head on LEDs and drives a car; in lessons 5 and 6 the user trains models of their own
(`colab.ipynb`, or `./teach.sh` / `./mine.sh` in esp32-robot on a GPU). The user wants to learn by doing. Your job:
get the board flashed, read the outputs with them, explain the numbers in their words, and invent nothing.
Every number in `README.md` is measured; if theirs differ, show both.

## The repos

| lesson | repo | flash | talk | on the laptop, no board |
|---|---|---|---|---|
| 1 program | `moudrkat/esp32-ai` | no build: `hf download Unt1l1f1nd/esp32-tiny-coding-model esp32-oled-full.bin --local-dir .` then `esptool --chip esp32s3 --port <port> write-flash 0x0 esp32-oled-full.bin` (building it: `scripts/deploy.sh oled`, needs a trained model) | `python -m serial.tools.miniterm <port> 115200` | `research/oled/lang.py` reference interpreter |
| 2 temperature | `moudrkat/maxwell-on-a-chip` | `./flash.sh` | the screen | `cc -O2 -o host/maxwell host/maxwell.c -lm && host/maxwell 28 demon` (`sample.py` needs a checkpoint from `./train.sh`) |
| 3 attention | `moudrkat/attention-in-your-hand` | `./flash.sh` | `python talk.py`, `@tri`, `@head L H` | none yet; the square is the point |
| 4 wheels | `moudrkat/esp32-robot` | `./flash.sh` | `python talk.py` | `research/robot/` scripts |
| 5 a trick | `colab.ipynb` or `./teach.sh` | `MODEL=model-teach ./flash.sh` | `python talk.py` | the notebook asks the model |
| 6 your robot | `colab.ipynb` or `./mine.sh robots/<name>` | `MODEL=robots/<name>/model ./flash.sh` | `python talk.py` | the notebook asks the model |

Clone the repo of the lesson next to this one and run its commands from its root. Each has `THIRD_PARTY.md`
for what is slvDev's.

## Buying the parts, where the user lives

Before anything is ordered, ask which country the user is in and which lessons they want to do now (lesson 1 is three
things; 5 and 6 need nothing). Then, for each part in the README's shopping list:

- Search shops that deliver there: a local electronics shop first (e.g. LaskaKit in Czechia, Botland in Poland,
  Pimoroni/The Pi Hut in the UK, Adafruit/DigiKey in the US), and AliExpress as the cheap, slow option.
- Use the exact names from the list. The board must say **N16R8** (16 MB flash, 8 MB PSRAM); an N8R2 or a plain
  ESP32 will not hold the model. The rangefinder should be the 3.3 V kind (RCWL-9610).
- Show a short table: part, shop, link, price in their currency, delivery time. Say which prices you saw and which
  you could not check.
- Never buy anything yourself or enter payment details. The user orders.

## Setup that is the same everywhere

- `arduino-cli core install esp32:esp32` and `arduino-cli lib install "Adafruit SSD1306" "Adafruit GFX Library"`.
- `esptool` on the path (`pip install esptool`), the board on `/dev/ttyACM0` (pass another port to `flash.sh`).
- The N16R8 board (16 MB flash, 8 MB PSRAM). Other ESP32 boards will not hold the model.
- Models are trained on a GPU machine; the user's laptop never needs a model, only the exported `model.bin`.

## What to check before saying "done"

- Lesson 1: the screen shows the program, then the picture. A `?` is a refusal, not a crash.
- Lesson 2: the screen shows the temperature, the phase (SOLID/LIQUID/GAS) and the entropy; BOOT shows DEMON.
- Lesson 3: `@tri` first. A standing test picture that looks right does not prove the timing; let the model
  write and watch for white rows (that is the LED timing problem; SPI with DMA fixes it).
- Lesson 4: the user decides what is wired. Never claim a sensor works that is not on the car.

## Do not

- Do not change training data, models or measured JSON in the repos. Rerun, do not edit.
- Do not describe the thermometer as physics in lesson 2: the maths is exact, the thermometer is theatre, and
  the README says so. Keep that line.
- Do not show the robot doing things it cannot do. If a request fails, say it failed.
