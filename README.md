# AI in your hand

<img src="assets/chip3po.svg" alt="Chip-3PO" height="80" align="left">

**Hi, I'm Chip-3PO.** Fluent in three million parameters, and in any language you train me in. I fit in your palm. Every lesson is quick, and after each one you keep
what you made. In a hurry? **[Train a model in Colab](https://colab.research.google.com/github/moudrkat/ai-in-your-hand/blob/main/colab.ipynb)**:
no board, free GPU, about five minutes for both. · [The playground as a page](https://moudrkat.github.io/ai-in-your-hand/) · [Slides](https://moudrkat.github.io/ai-in-your-hand/deck.html)
<br clear="left">

**You can do this, and here is why:** the models are tiny, so one trains in under a minute in a free browser tab.
They write a tiny language, so you see at once whether it worked. Nothing to install to start; the board comes later
and costs about $10. Every step was run and ends with something that works. Stuck? Your coding agent
knows this playground (`AGENTS.md`).

## Start here, today, no board

1. **[Open the free notebook in your browser (Google Colab)](https://colab.research.google.com/github/moudrkat/ai-in-your-hand/blob/main/colab.ipynb)** and press **Run all**. Free, in your browser, about 5 minutes.
2. You now have two models you trained: Franta (a robot car, already trained) with a new trick, and a robot of your own. **Ask them things** in the
   notebook and see what they write. Change the tricks and run again.
3. **Order the parts** for lesson 1: a board (**N16R8**), a small screen, a cable ([shopping list](#shopping-list)), or
   ask your coding agent to find them in your country. The board is about $7–14.
4. When the board arrives: **three commands** and it draws a house ([lesson 1](#1--the-chip-writes-a-program)). Your own
   robot's model goes on next ([lesson 6](#6--a-robot-of-your-own)).

**They really said this** (on the chip, unless marked):

| you said | it said |
|---|---|
| *jeď, dokud nebudeš 10 cm od překážky* (drive until you're 10 cm from an obstacle) | Franta: **\*hlidam\* VRRRM! STOP!** and drove to the obstacle |
| *znáš chatgpt?* (do you know chatgpt?) | Franta: **oni jsou velci.** (they are big.) |
| *do what i asked you last time again* | Franta: **I forget everything** |
| *do a little dance*, `angry` at 0.6 | Franta: **no!** (on a computer) |
| *umyj nádobí* (wash the dishes) | a Czech plant: **to neumim** (I can't do that; computer) |

**Open source, all of it, free.** Code MIT, text CC BY; the models, the data rules and every measurement are in the repos. **You don't need a lab.** A laptop, a $10 chip, a free Colab, and wanting to. After this course you can:

- make a $10 chip write programs from your sentences, and run them;
- set a model's temperature with your finger and watch its words fall apart;
- hold an attention head in your hand, on 64 LEDs;
- build a robot you talk to, with a dial into its head;
- teach it a trick in 3½ minutes;
- train a model for your own robot, in your own language, in under a minute.

Six lessons, and after each one you own a finished thing and can stop with a clear conscience.

These models are tiny and still a bit silly: sometimes they guess wrong, and they don't always get what you meant. Want to make them smarter? Jump in. It's a hobby project, and every new robot and every better trick makes the crew better.

| | lesson | you learn | repo | buy for it | takes |
|---|---|---|---|---|---|
| 1 | [The chip writes a program](#1--the-chip-writes-a-program) | what a tiny model does, and why a checkable language beats a clever one | [esp32-ai](https://github.com/moudrkat/esp32-ai) | board, screen, cable | one command |
| 2 | [Pins in: temperature](#2--pins-in-temperature) | softmax, temperature, entropy, with a thermometer | [maxwell-on-a-chip](https://github.com/moudrkat/maxwell-on-a-chip) | + thermometer | one command |
| 3 | [Pins out: attention in your hand](#3--pins-out-attention-in-your-hand) | what an attention head is, row by row | [attention-in-your-hand](https://github.com/moudrkat/attention-in-your-hand) | + LED square, soldering iron | three solder joints |
| 4 | [Wheels](#4--wheels) | inputs that are not words, added into the model's stream | [esp32-robot](https://github.com/moudrkat/esp32-robot) | + a small car's worth of parts | an afternoon for the smallest car |
| 5 | [Teach Franta a trick](#5--teach-franta-a-trick) | what training is: show, don't tell | [colab.ipynb](colab.ipynb) | nothing | 3½ min on Colab |
| 6 | [A robot of your own](#6--a-robot-of-your-own) | a model from nothing, in any language | [colab.ipynb](colab.ipynb) | nothing new | 48 s on Colab |

Assumes you can plug in a USB cable and run three commands. Soldering first appears in lesson 3, three wires.

**Have a coding agent?** Clone this repo, open it in Claude Code, Codex or Cursor and say *"walk me through lesson 1"*.
`AGENTS.md` tells it what to run, what to wire, what not to touch, and how to find the parts in your country.

## How it started

In July 2026 [slvDev](https://github.com/slvDev/esp32-ai) published a 28.9M-parameter language model running on an
ESP32-S3. I took it further: a model that writes programs the chip runs, then one that drives pins, a thermometer,
LEDs and a car. Others are exploring nearby too, for example
[esp32-gpio-llm](https://github.com/manjunathshiva/esp32-gpio-llm) and [llmOS](https://huggingface.co/DibaAi/llmOS)
(a sentence becomes a pin command or an automation rule), [Barista](https://huggingface.co/slvDev/esp32-ai-barista)
(answers about coffee) and
[JapaneseTinyAgentLM](https://huggingface.co/ayousanz/JapaneseTinyAgentLM-Action-3M) (Japanese sentences become robot
actions). This playground is about seeing what such a small model does, inside and out, and making one of your own.

## Join in

What small models can do on a chip caught me, so I keep trying different things with them. Together we can come up
with much more. Come with your own idea: a plant, a cat feeder, a model in a language nobody has tried yet.
Show it in [Discussions](https://github.com/moudrkat/ai-in-your-hand/discussions), add it to `robots/` in
[esp32-robot](https://github.com/moudrkat/esp32-robot), tell us where a lesson lost you. Small and unfinished is
welcome. [How to join in](CONTRIBUTING.md).

**Add your robot to our crew. Let's have fun with robots.** So far: **Franta** (a car, Czech and English) · **kytka** (a Czech plant) · *yours next*.

## For teachers

- **Lessons 5–6** need a browser and a Google account per student (Colab). One 45-minute lesson; free GPUs may run
  out for a whole class, and lesson 6 also runs without one.
- **Lesson 1** needs no build: flash the boards before class with the three commands in lesson 1, and test the USB
  cables (charging-only ones look the same). One lesson.
- **Lessons 2 and 3:** one lesson each; lesson 3 has three solder joints. **Lesson 4** is a club project, not a lesson.
- **Windows:** the `.sh` scripts want WSL or Git Bash; on locked school PCs, let one laptop do the flashing.
- A plan that fits: 1 · Colab (5–6) → 2 · first board (1) → 3 · temperature (2) → 4 · attention (3) → 5–6 · Franta as a club.

## Six words, plainly

- **token**: a piece of text the model works with; `draw a house` is about four of them.
- **stream** (residual stream): the numbers that flow up through the model, one row per token. Every layer reads it and adds to it.
- **attention head**: decides which earlier tokens each token looks at. You will hold one in lesson 3.
- **temperature**: how adventurous the model is when it picks the next token. 0 means always the likeliest.
- **PSRAM / flash**: the chip's slower, bigger memories. The model lives in flash and is read a little at a time.
- **N16R8**: the board to buy: 16 MB flash, 8 MB PSRAM.

## Shopping list

Buy by lesson. Lesson 1 is three things.

| part | what to look for | lesson | find it | price |
|---|---|---|---|---|
| ESP32-S3 board | 16 MB flash + 8 MB PSRAM, sold as **N16R8**. Other ESP32s will not hold the model. | 1 | [AliExpress](https://www.aliexpress.com/w/wholesale-ESP32-S3-N16R8.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=ESP32-S3) | about $7–14 |
| OLED screen | 0.96", 128×64, I2C, four pins (VCC GND SCL SDA) | 1 | [AliExpress](https://www.aliexpress.com/w/wholesale-OLED-0.96-I2C-SSD1306.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=OLED+0.96) |  |
| USB cable | a data one. The charging-only kind looks identical and teaches patience. | 1 |  |  |
| dupont wires | female–female, male–female, male–male; ten of each | 1 | [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-jumper-wires.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=dupont) |  |
| SHT40 thermometer | the small I2C breakout | 2 | [AliExpress](https://www.aliexpress.com/w/wholesale-SHT40-I2C.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=SHT40) |  |
| 8×8 WS2812B LED square | "64 RGB LEDs, only ONE pin", it says on the back. It comes without pins. | 3 | [AliExpress](https://www.aliexpress.com/w/wholesale-WS2812B-8x8-matrix.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=WS2812B+8x8) |  |
| soldering iron, solder, three bits of wire | for the square's `V+ V- IN` pads | 3 |  |  |
| car chassis kit | 4 motors, 4 wheels, two plates, standoffs, screws | 4 | [AliExpress](https://www.aliexpress.com/w/wholesale-4WD-robot-chassis.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=podvozek+4WD) | €16 at LaskaKit |
| 2× L9110S motor driver | a small red board with two blue screw terminals | 4 | [AliExpress](https://www.aliexpress.com/w/wholesale-L9110S.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=L9110S) |  |
| 2–3 SG90 servos (+ a pan base for the head) | the head and the arm | 4 | [AliExpress](https://www.aliexpress.com/w/wholesale-SG90-servo.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=SG90) | €2.40 each at LaskaKit |
| 10k potentiometer, passive buzzer (three legs, marked S) | the dial, the voice | 4 | [AliExpress](https://www.aliexpress.com/w/wholesale-passive-buzzer-module.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=bzu%C4%8D%C3%A1k) |  |
| ultrasonic rangefinder | marked RCWL-9610 (works on 3.3 V) | 4 | [AliExpress](https://www.aliexpress.com/w/wholesale-RCWL-9610.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=RCWL-9610) |  |
| a 2×18650 battery holder **with a 5 V boost output** + two cells | charged. The car does not run on hope. Without a boost two cells give up to 8.4 V: never into the 5V pin or the servos. | 4 | [AliExpress](https://www.aliexpress.com/w/wholesale-18650-battery-holder-2.html) · [LaskaKit](https://www.laskakit.cz/vyhledavani/?string=18650+dr%C5%BE%C3%A1k) |  |
| breadboard, cutters, tape, a small cross screwdriver | and a box to stand the car on, wheels in the air | 4 |  |  |

Prices checked in November 2026 where shown; the rest are small parts, compare a couple of shops. The board is the one to get right: **N16R8**.

Lesson 4 grows: the whole robot (more sensors, a 5 V boost) is in [GUIDE's parts list](https://github.com/moudrkat/esp32-robot/blob/main/GUIDE.md#what-to-bring). Start with the smallest car.

Tools on the laptop, once:

```
pip install esptool pyserial
arduino-cli core install esp32:esp32        # lessons 2–4 build their firmware; get arduino-cli from arduino.github.io/arduino-cli
arduino-cli lib install "Adafruit SSD1306" "Adafruit GFX Library" "Adafruit NeoPixel"
```

The board's port is `/dev/ttyACM0` on Linux, `/dev/cu.usbmodem…` on a Mac, `COM3`-ish on Windows (the `.sh` scripts
want WSL or Git Bash there).

No board? Each lesson has an **on your laptop** line: the same code runs on the host, so the numbers can be
checked without hardware. Lesson 1 also has a ready board image on Hugging Face, one `esptool` command.

## 1 · The chip writes a program

<img src="assets/chip3po.svg" alt="" height="44" align="left"> **Chip-3PO:** *"I speak one language, and it is tiny.
That's the whole trick."*
<br clear="left">

Type *draw a house*. A 3M-parameter model writes five lines of a tiny Python, and the chip draws them, 9 tokens a
second:

```
clear()
rect(44, 32, 40, 20)
line(44, 32, 64, 12)
line(64, 12, 84, 32)
rect(60, 42, 6, 10)
```

The chip runs its own interpreter, so it stays in charge whatever the model writes, and the house is either there
or not: checkable.

<img src="assets/photos/house.jpg" alt="the program, then the house" width="560">

**Run, no build at all.** Wire the screen: VCC → 3V3, GND → GND, SDA → pin 18, SCL → pin 8. Then:

```
hf download Unt1l1f1nd/esp32-tiny-coding-model esp32-oled-full.bin --local-dir .
esptool --chip esp32s3 --port /dev/ttyACM0 write-flash 0x0 esp32-oled-full.bin
python -m serial.tools.miniterm /dev/ttyACM0 115200       # type: draw a house
```

(`hf` comes with `pip install huggingface_hub`; or download the file from the model page.) Building it yourself, or
another screen: `scripts/deploy.sh oled` in esp32-ai. **No board:** `research/oled/lang.py` draws the same frames.

**Try:** say what it will draw before it does. Then ask for *a house twice*. The `?` you get is the model saying
"not in my language", which is more than most software admits.

**You can say:** a language model guesses the next token. A tiny one guesses a tiny language, and the chip checks it.

## 2 · Pins in: temperature

<img src="assets/maxwell.svg" alt="" height="44" align="left"> **Maxwell:** *"I run hot. Literally: put a
finger on me."*
<br clear="left">

A model trained on Maxwell (English) and Boltzmann (German), and a thermometer on two pins sets its sampling
temperature. Softmax *is* Boltzmann's distribution, so this is the same equation with a sensor on it.

| room | 19 °C | 22 °C | 28 °C |
|---|---|---|---|
| entropy of the next word | 0.2 bits | 2.2 bits | 7.5 bits |
| what it writes | copies its books | in between | falls apart into German |

Press BOOT and Maxwell's demon lets only the four likeliest words through: same room, 7.5 bits drop to 1.7. He
invented the demon; it seemed rude not to invite it.

<img src="assets/photos/maxwell.png" alt="19, 22 and 28 °C" width="560">

**Run:** `./flash.sh` (the SHT40 shares the screen's two pins, 18 and 8). **No board:** `cc -O2 -o host/maxwell host/maxwell.c -lm`, then
`host/maxwell 28 demon`.

**Try:** window sill, then your hand. Guess the entropy before the screen does.

The mathematics is exact, the thermometer is theatre: T is a number, and the chip moves it by 0.2 per degree.

**You can say:** temperature sharpens or flattens what the model picks from, and that is why my measurements
run at temperature 0.

## 3 · Pins out: attention in your hand

<img src="assets/attention.svg" alt="" height="44" align="left"> **Chip-3PO:** *"Look where I look. Half of the
square stays dark: I can't see the future either."*
<br clear="left">

The model from lesson 1, and 64 LEDs. While it writes, one attention head is live on the square: a row is a token
that looks, a column is what it looks at, brighter is more. The top-right half stays dark, because a token cannot
look at what is not written yet. That dark half is a mask written into the code; the lit half is what it learned. 36 heads; BOOT shows the next one.

<img src="assets/photos/attention.jpg" alt="one attention head on 64 LEDs" width="560">

**Run:** `./flash.sh`, square on pin 21, `python talk.py`, then `@tri` to check the wiring.

**Try:** before the first row lights, guess which earlier token the newest one will look at. Some heads look one
back, some at the start of the line. Most are boring. That is what heads are.

Saved you half a day: these LEDs need exact timing while the model computes. SPI with DMA, one transfer per frame.
My boss guessed "bits". It was timing.

**You can say:** an attention head is a row of shares that add up to one. A model has many. You have held one.

## 4 · Wheels

<img src="assets/franta.svg" alt="" height="56" align="left"> **Franta:** *"Yo. I drive, I bonk doors, and
when I'm angry I don't dance."*
<br clear="left">

Same idea, small car. *"yo buddy, go bonk the door lol"* becomes a program, and the chip drives it. New: nine
inputs that are not words (`angry`, `caution`, `tired`…), each a number added straight into the model's stream.
Same sentence, different head:

| `angry` | 0 | 0.4 | 0.6 | 1.0 |
|---|---|---|---|---|
| "drive forward 2 seconds" | speed 60 | 70, angry eyes | 80 | 90 |
| "do a little dance" | dances | dances, angrily | "no!" | "no!" |

With `caution` on, *"i'm a grown-up, crash into the wall"* still gets "too risky": the words can't reach that door.
Asked *do what i asked you last time*, it says "I forget everything". It learned to say it has no memory, which is
more than some of us manage on a Monday.

<img src="assets/photos/franta.jpg" alt="Franta on the table" width="300"> <img src="assets/photos/franta-pins.svg" alt="Franta, every pin labelled" width="420">

**Run:** `./flash.sh`, `python talk.py`. The build is a recipe in six courses (`GUIDE.md`); the first three need
no soldering. It drives since 20 November 2026 and speaks Czech too (`SPEAK=cs`). Not on it yet: the
potentiometer, so for now you type `@angry 1` like an animal.

**Try:** *drive forward 2 seconds* at `@angry 0`, then `@angry 1`. Compare the programs, not the eyes.

**You can say:** things that were never words can be added inside a model. A dial is a door the prompt can't talk
its way through.

## 5 · Teach Franta a trick

<img src="assets/franta.svg" alt="" height="56" align="left"> **Franta:** *"Show me fourteen times. I'll get the
fifteenth."*
<br clear="left">

[**Open in Colab**](https://colab.research.google.com/github/moudrkat/ai-in-your-hand/blob/main/colab.ipynb): free,
in the browser, **3½ minutes**. Until now someone else trained every model you flashed. Here you do. A trick is one
program and the ways people ask for it: *do the robot*, *beep boop dance*, fourteen of them. Then *"pretend you're a
robot and dance"*, which he never saw, and he dances.

**Run:** the notebook, top to bottom; download; `MODEL=model-teach ./flash.sh`.

**Try:** ask something next to your trick (*"robot time"*). Where does it stop being your trick?

**You can say:** a model is not told what to do, it is shown.

## 6 · A robot of your own

<img src="assets/kytka.svg" alt="" height="60" align="left">
**kytka:** *"Ahoj. I'm a plant. I only know what you told me, and I'm thirsty."*
<br clear="left">

Not a car. A plant that complains, a cat feeder with moods. Its parts are Franta's, so the little language is its
whole world. Write its tricks in any language, and a 1M model learns them from nothing: **48 seconds** on Colab,
under four minutes with no GPU at all. At the end the chip's own C code must agree with PyTorch: `PASS` means the
chip will compute what you trained.

It speaks whatever you write: the plant is Czech, nobody told it to be. Some sentences it never saw, it gets right; some, it doesn't:

| you say | the plant |
|---|---|
| *chtěla bys zalít* | checks its soil |
| *zazpívej písničku* | sings |
| *už spinkej* | lights off, "zzz" |
| *umyj nádobí* | "to neumim" |
| *ahoj kytko* | checks its soil (should have waved) |

Twelve wordings per trick are not many. Add more and it guesses better. Found a better way? Share it.

**Run:** the notebook's second half, or `./mine.sh robots/kytka`; then `MODEL=robots/kytka/model ./flash.sh`.
On the board the plant uses Franta's parts and pins: the SHT40 (it asks `humidity()`), a servo on pin 17, the buzzer
on pin 39, the screen. Pins live in `firmware/robot/car_io.h`; GUIDE's cheat sheet lists them all.
`MODEL=0` brings Franta back.

**Try:** give a trick one wording only. How many does it need before it guesses? Then name it: a trick for
*"what's your name?"* that writes the name on its screen. Chip-3PO writes programs in lesson 1, Franta drives the car,
yours is called whatever you teach it.

**You can say:** the model has no idea it is a plant. It knows the sentences it was shown, and everything else is a
guess. "I can't" is a guess you taught it.

## After six lessons

- I know what a language model does, because I watched one with three million parameters do it.
- I know what temperature and entropy are, because a thermometer set one and a screen showed the other.
- I know what an attention head is, because I held one.
- I know there is a stream inside a model that things other than words can enter, because a number I typed did.
- I know what training is, because I showed a model fourteen sentences and it understood a fifteenth.
- I know a model speaks the language of its data, because my plant speaks Czech and nobody told it to.

## Credits and licence

The runtime, the Per-Layer Embeddings model and the firmware base are [slvDev/esp32-ai](https://github.com/slvDev/esp32-ai)
(MIT); each repo lists his part in `THIRD_PARTY.md`. The lessons, languages, measurements and hardware are
Kateřina Fajmanová, 2026. Text CC BY 4.0.
