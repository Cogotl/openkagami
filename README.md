# OpenKagami
### The logo is coming soon!

OpenKagami is an open-source motion capture engine built on a Python backend. It is currently in development, and hopefully I can get a build out by mid-2027.

## AI USE DISCLAIMER

> "So, apparently slop has become a sufficient enough infection to warrant a full-on declaration. Hah." — Cogotl

As a soft and squishy human being with **MY FLESHY PINK NEURON FILLED BRAIN**, every line of code in this project is written by my fleshy *HUMAN* fingers, with *BODY HEAT* and all that good *HUMAN* stuff.
The mocap feature uses AI to more accurately track the motion and position of your face, but does not provide any generative (*cough cough* slop) content, nor was it used to generate any code. And unlike big corporations that I can't name for legal reasons but we all know who we are talking about, this AI is lightweight enough to run **entirely locally on your own machine.** (AMAZING, AMIRITE?!?!?!) No obnoxious cloud nonsense or something about token limits etc. The program is designed to run entirely on your computer. TLDR: The AI is a tool the program *uses*, not the thing that *wrote* the program.

## REQUIRED SPECS
In order to run the required AI models, the following specs are recommended. (Note: this is a rough estimate, as the project is still in a very early stage.)
* RAM: 8GB of RAM. 16 if you can spare it, but in this economy that is hard, so rest assured I am trying my utmost hardest to make this program as compact as possible.
* GPU: An NVIDIA (CUDA) GPU is recommended for the AI to run fast enough to capture motion in real time. Intel GPUs (for example, Lunar Lake) are currently experimental, and I *am* working with bleeding-edge programs. AMD support is planned, but as far as I am aware, none exists as of the time of writing. Preferably 4–8 GB of VRAM, though integrated graphics (iGPU) should work fine.
* OS: I am currently coding this on Linux, and Linux (Ubuntu/Arch) compatibility will be my utmost consideration. I may focus on other bases like Debian or other OSes in the future, though.