# oxalis.

> A wearable clover that remembers the places you've been.

## Project Owner

**Name:** Vicky Ji
**Virginia Tech Email:** yutongji@vt.edu

## Project Overview
Oxalis is a clover-shaped wearable that explores the relationship between past and present experiences. Using EEG and visual place recognition, it maintains a persistent memory of previously encountered environments. When you return somewhere familiar, Oxalis aims to help you rediscover an experience associated with that place.

I chose the clover because finding a four-leaf clover feels a lot like remembering something unexpected. You find something special in a place you've passed a hundred times.


## What I Hope to Learn
How can a wearable use neural signals and environmental context to help people reconnect with past experiences?

I'm interested in how experiences become connected over time and whether physiological signals can provide additional context when revisiting a familiar environment. From an engineering perspective, I want to explore low-noise neural signal acquisition and real-time FPGA processing, and understand how these technologies can support a persistent memory system.

## Design and Implementation
Oxalis began as ESPURR, a wearable robotic cat whose ears moved in response to changes in EEG activity. I implemented a 101-tap FIR filter and RMS detector in Verilog on a PYNQ-Z2, using AXI DMA and adaptive detection on the ARM processor to drive a servo. All 2,000 tested FIR outputs matched my Python reference model.

Once I got the robot to respond to an experience, I started wondering what it would mean for it to remember one. I wanted to explore how past experiences could shape its behavior months later, which led me to redesign ESPURR around memory formation and associative recall.

I'm now developing Oxalis using EEG, computer vision, audio, motion, and touch. Future work includes a custom EEG acquisition PCB, a mechanical clover that unfolds upon recognition, and a private archive connecting experiences across time.
Oxalis began as ESPURR, a wearable robotic cat whose ears moved in response to changes in EEG activity. I implemented a 101-tap FIR filter and RMS detector in Verilog on a PYNQ-Z2, using AXI DMA and adaptive detection on the ARM processor to drive a servo. All 2,000 tested FIR outputs matched my Python reference model.

## Bill of Materials

| Item | Qty. | Estimated cost | Link |
| --- | ---: | ---: | --- |
| PYNQ-Z2 FPGA + ARM board | 1 | $158.90 | [Newark](https://www.newark.com/tul-corporation/1m1-m000127dev/tul-pynq-z2/dp/13AJ3027) |
| Custom EEG acquisition PCB | 1 | TBD | TBD |
| Arducam B0591 1080p HDR USB Camera Module | 1 | $19.99 | [Amazon](https://www.amazon.com/dp/B0FX47YSJQ) |
| 304 stainless steel dowel pin (2 × 20 mm) | 2 | [Amazon](https://www.amazon.com/dp/B0F28WJHJW) |
| Compression spring (4 mm OD × 0.3 mm wire × 15 mm) | 1 | [Amazon](https://www.amazon.com/dp/B08VDLX4NG) |
| Custom 3D-printed clover enclosure and cover | 1 | PLA |
| Custom 3D-printed concealed hinge assemblies | 2 | PLA |
| Custom 3D-printed sliding latch | 1 | PLA |


## Timeline and Milestones

| Milestone | Target Date | Status |
|---|---|---|
| Stage 1 | Early Nov. | Complete |
| Stage 2 | TBD | In Progress |

## Progress Log
### 2026-10-06
- set up the PYNQ-Z2 and verified ARM/Linux access over UART.

### 2026-10-08
- verified ARM–FPGA communication using onboard LEDs and switches.
- implemented synthetic EEG processing with RMS-based event detection and consent-controlled LED responses.

### 2026-10-09
- configured Vivado 2025.2 for the PYNQ-Z2 and implemented a 3-tap FIR filter in Verilog.

### 2026-10-14
- designed and deployed a custom AXI GPIO overlay, verifying ARM–FPGA communication through Python-controlled hardware.

### 2026-10-15
- integrated the 3-tap FIR filter with AXI GPIO and verified sample-valid timing through simulation.

### 2026-10-16
- designed a 101-tap 8–13 Hz FIR bandpass filter in Python using a Hamming window.
- quantized coefficients to Q1.15 fixed-point format and began Verilog implementation.

### 2026-10-18
- implemented the 101-tap FIR filter using a sequential multiply-accumulate architecture and output saturation.
- verified all 101 impulse-response outputs against the fixed-point reference.

### 2026-10-22
- verified FIR frequency response, reset behavior, saturation, and output timing in Vivado.
- matched all 300 Python reference outputs and began AXI4-Stream integration.

### 2026-11-03
- integrated FIR101 with AXI DMA and achieved timing closure at 50 MHz with +6.870 ns slack.
- processed recorded Muse 2 EEG from the HEROIC dataset, matching all 2,000 FPGA outputs with Python.
- evaluated RMS-based event detection using a 0.5-second window and 20 µV threshold.

### 2026-11-05
**stage 1 complete: FPGA-based EEG processing**

- integrated FIR101, AXI DMA, RMS detection, and event counting on the PYNQ-Z2.
- pipelined the RMS detector, achieving +4.032 ns timing slack at 50 MHz.
- implemented adaptive event detection with baseline tracking, artifact rejection, and cooldown.
- demonstrated EEG-triggered servo actuation and verified 2,000/2,000 matching FPGA outputs.
- began Stage 2 planning and component selection.

### 2026-12-15
**project transition from espurr to oxalis**

While developing ESPURR, I became increasingly interested in how a system could remember experiences and recognize familiar environments. This led to Oxalis, a clover-shaped wearable that uses neural signals and environmental context to help resurface past experiences.

- defined the wearable sensing and memory architecture.
- planned a custom EEG acquisition PCB while retaining the existing FPGA processing pipeline.

### 2026-12-21
- implemented MobileNetV2 feature extraction and cosine similarity-based place recognition.
- added adaptive image capture, redundancy detection, and temporal consistency checks.
- developed memory consolidation, location discovery, and recognition benchmarking tools.
- passed all seven synthetic integration tests.

### 2026-12-22
- simulated differential EEG input filtering, thermal noise, and electrode impedance effects in LTspice.
- selected preliminary 10 kΩ resistors and 2.2 nF differential capacitors.
- implemented the first EEG input channel in KiCad.

### 2026-12-24
- expanded input filtering to all four ADS1299-4 channels.
- designed power decoupling, reference, bias feedback, and SPI interface circuitry.
- selected a rechargeable 7.4 V battery architecture.

### 2026-12-26
- simulated analog and digital regulator performance, including startup, transient response, and PSRR.
- characterized electrode impedance sensitivity, thermal noise, and shared-reference crosstalk.
- reviewed schematic connections against TI datasheets and implemented preliminary digital isolation.

### 2026-12-28
- added battery input protection and electrode protection placeholders.
- compared the acquisition circuitry against OpenBCI Cyton and TI's ADS1299 evaluation board.
- evaluated electrode technologies and selected the nRF52840-based Raytac MDBT50Q-1MV2 for wireless acquisition.

### 2026-12-29
**wireless EEG acquisition schematic complete**

- redesigned the acquisition board for battery-powered BLE communication while retaining FPGA-based processing.
- integrated ADS1299-4 SPI communication and SWD programming interfaces.
- designed battery monitoring, undervoltage shutdown, manual startup, and power-on reset circuitry.
- simulated battery threshold tolerances and shutdown behavior using LTspice behavioral models.
- assigned all 92 footprints and resolved schematic ERC errors.

### 2026-12-30
**stage 2 prelim EEG PCB layout complete**

- designed a 60 × 50 mm four-layer PCB with dedicated ground and split analog/digital power planes.
- completed component placement and routing for all 116 nets, including four differential EEG channels, SPI communication, BLE, and power management.
- optimized routing, reducing total track length from 1,301 mm to 1,215 mm.
- reorganized debugging test points and added labeled SWD programming connections.
- completed silkscreen cleanup and 3D mechanical inspection, resolving all local DRC errors and warnings.
- integrated component STEP models and verified Bluetooth module footprint dimensions against KiCad's reference footprint.
- prepared a preliminary BOM with an estimated component cost of $78.80 per board.
- developed an initial failure modes and effects analysis (FMEA) covering 17 potential failure modes.
- planned a modular electrode protection daughterboard to support interchangeable scalp and in-ear electrode configurations.
- defined a breadboard-based synthetic EEG testing approach for validating acquisition and FPGA processing before human-contact testing.
  
### YYYY-MM-DD
Describe what you worked on, what was completed, any problems you encountered, and what you plan to work on next.

## Project Files
<img width="1278" height="707" alt="image" src="https://github.com/user-attachments/assets/f2c33960-5af1-418e-9c8b-72b6acf90280" />

<img width="881" height="722" alt="image" src="https://github.com/user-attachments/assets/829bbc03-0691-43b4-8543-88973d1be6ff" />

<img width="743" height="852" alt="image" src="https://github.com/user-attachments/assets/93c8543b-7863-4a64-9151-6bd34361f7dc" />

<img width="727" height="489" alt="image" src="https://github.com/user-attachments/assets/67aefa13-8979-44ec-8ef2-fa3a697ec24c" />






Organize and document important project files in this repository. Depending on the project, this may include:

- Source code
- KiCad files
- Schematics
- PCB layouts
- CAD files
- Datasheets
- Test results
- Documentation

## Useful Links

Add any references, datasheets, documentation, tutorials, or other resources relevant to the project.
Sample dataset for eeg input tests (muse 2) : https://zenodo.org/records/11493897 
