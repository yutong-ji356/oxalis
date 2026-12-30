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
| OV5640 camera breakout | 1 | $12.50 | [Adafruit](https://www.adafruit.com/product/5839) |
| MEMS microphone | 1 | TBD | TBD |
| SG90 micro servo | 1 | Existing | — |

## Timeline and Milestones

| Milestone | Target Date | Status |
|---|---|---|
| Stage 1 | Early Nov. | Complete |
| Stage 2 | TBD | In Progress |

## Progress Log
### 2026-10-06 
Received the PYNQ, did initial setup with flashing .img onto board and ARM/Linux access verified over UART.

### 2026-10-08
Verified ARM-FPGA communication through built in LED control and switches. Implemented and visualized a synthetic EEG processing pipeline using amplitude-based (RMS) event detection with FPGA-controlled LED responses activated only when consent was enabled. 

### 2026-10-09
Configured Vivado 2025.2 for the PYNQ-Z2 and developed an initial 3-tap FIR filter in Verilog to prepare for larger tap FIR filters for EEG. Learned FPGA filtering fundamentals like FIR coefficients, bit-width management, and sample-valid control.

### 2026-10-14
Implemented and validated a custom Zynq-7000 AXI GPIO hardware design in Vivado, completing synthesis, implementation, and bitstream generation. Successfully deployed the custom overlay to the PYNQ-Z2 and verified ARM–FPGA communication by controlling a physical LED through Python.

### 2026-10-15
Integrated the 3-tap FIR filter into the PYNQ-Z2 Block Design using AXI GPIO for data and control signals. Verified sample-valid logic through simulation and successfully validated the hardware design in Vivado.

### 2026-10-16
Designed and validated a 101-tap 8–13 Hz FIR bandpass filter in Python using a Hamming window and simulated EEG signals. Converted coefficients to 16-bit Q1.15 fixed-point format and exported them for Vivado. Initialized the Verilog FIR module with coefficient storage, sample buffering, and sequential sample accumulated architecture.

### 2026-10-18
Finished the 101-tap EEG alpha-band FIR filter in Verilog using a sequential MAC, Q1.15 coefficients, and output saturation. Verified all 101 impulse-response outputs in Vivado, confirming that the filter correctly stores previous samples and performs the fixed-point accumulated (from past samples) calculations. Going to test if 101-tap FIR passes frequencies inside the alpha band and attenuates frequencies outside it next. After that AXI DMA integration.

### 2026-10-22
Completed and verified the 101-tap P300 lowpass FIR filter in Vivado. Passed frequency-response tests at 5–25 Hz, matched all 101 impulse-response outputs and 300 Python reference outputs, and verified reset, saturation, and output-valid timing. Began implementing the AXI4-Stream wrapper for DMA integration with the PYNQ-Z2.

### 2026-11-03
Finished the AXI4-Stream wrapper and connected the 101-tap FIR filter to AXI DMA on the PYNQ-Z2. Tested the full pipeline on hardware and matched all 300 outputs with Python. Cleaned up the old FIR3 and GPIO connections, regenerated the bitstream, and passed timing at 50 MHz with +6.870 ns slack.

Loaded real Muse 2 EEG from the HEROIC dataset and resampled it from 256 Hz to 100 Hz for FPGA processing. Tested 2,000 EEG samples through the AXI DMA and FIR101 pipeline on the PYNQ-Z2, matching all 2,000 outputs with Python. Analyzed EEG activity using a 0.5-second RMS window and tested a 20 µV threshold detector, identifying three activity events in the 20-second recording. 

### 2026-11-05
Stage 1 Complete.
Connected FIR101, AXI DMA, RMS detector, and event counter on PYNQ-Z2.
Fixed timing issues by pipelining the RMS detector (WNS: +4.032 ns at 50 MHz).
Tested recorded Muse 2 EEG triggering an SG90 servo through Arduino Uno.
Built a Python adaptive detector with rolling baseline, artifact filtering, and cooldown.
Tested two EEG recordings and verified 2000/2000 matching outputs across DMA transfers. Example picture below.

### 2026-11-05
Begun planning Stage 2 and verifying bill of materials.

### 2026-12-15

As I worked on ESPURR, I became more interested in what a robot could remember from an experience and how that memory could influence its future behavior. This led me to redesign ESPURR into Oxalis, a wearable clover that recognizes familiar environments and resurfaces past experiences.

- Defined the sensing architecture using EEG, computer vision, audio, motion, and touch.
- Planned a custom EEG acquisition PCB to replace the Muse 2 while retaining the existing FPGA processing pipeline.
- Shifted the research focus toward computational memory, associative recall, and forgetting.

### 2026-12-21
Vision work:
Implement MobileNetV2 feature extraction and cosine similarity-based place recognition.
Support multiple visual representations per location.
Add confidence margins and temporal consistency to reduce false recognition.
Implement adaptive image capture scheduling and redundancy detection.
Introduce bounded working memory and trusted/provisional memory separation.
Support user-assisted location identification and reversible memory consolidation.
Add evaluation and benchmarking tools for recognition accuracy, storage usage, and search latency.
Resolve ambiguity handling and consolidation bugs.
Pass all 7 synthetic integration tests.

### 2026-12-22
- Simulated differential frequency response and thermal noise in LTspice
- Evaluated electrode impedance and common-mode interference
- Compared differential capacitor values through parameter sweeps
- Selected preliminary 10k resistors and 2.2nF differential capacitors
- Implemented the first EEG input filter in KiCad

### 2026-12-24
- Expanded differential input filtering to all four EEG channels.
- Implemented ADS1299 power decoupling and internal reference capacitors.
- Added FPGA SPI interface, control signals and test points.
- Implemented preliminary bias feedback circuitry.
- Configured unused inputs, GPIO termination and internal clock selection.
- Selected a rechargeable 7.4 V LiPo battery architecture.
- Added battery input connector, power switch and input capacitors.

### 2026-12-26
- Simulated 5 V analog and 3.3 V digital power regulation, including startup, line/load regulation, transient response, and PSRR.
- Characterized EEG input filtering, electrode impedance sensitivity, thermal noise, and shared-reference crosstalk in LTspice.
- Cross-checked the regulator and ADS1299 schematic connections against TI's datasheets.
- Updated supply decoupling and added ISO7741 digital isolators for all eight FPGA–ADS1299 communication signals.
- Separated FPGA and EEG power and ground nets in preparation for isolated power delivery.

### 2026-12-28
- Added battery input protection, including a fuse, reverse-polarity diode, and power switch.
- Implemented bias feedback circuitry and added placeholders for electrode protection.
- Resolved schematic ERC errors and assigned 63 of 74 component footprints.
- Compared the EEG acquisition schematic against OpenBCI Cyton and TI's ADS1299 evaluation board.
- Evaluated capacitive and dry-contact EEG sensing approaches.
- Selected the nRF52840-based Raytac MDBT50Q-1MV2 for a planned transition to wireless EEG acquisition, preserving FPGA-based signal processing.
- Reviewed the preliminary wireless power budget and existing regulator capacity.

### 2026-12-29
- Redesigned the EEG acquisition schematic for battery-powered BLE communication using the Raytac MDBT50Q-1MV2, retaining FPGA-based signal processing.
- Integrated SPI communication between the ADS1299-4 and nRF52840, including SWD programming and debugging interfaces.
- Designed a dual-threshold battery monitoring circuit using the TPS3700 for low-battery warnings and undervoltage shutdown.
- Implemented manual startup, latched shutdown, and power-on reset using the HEF4013 and TPS3840.
- Simulated battery threshold tolerances, voltage recovery, startup timing, and automatic restart prevention in LTspice using behavioral models.
- Selected scalp EEG for the initial prototype while preserving support for future electrode configurations.
- Completed all 92 preliminary footprint assignments and verified schematic connectivity with zero ERC errors.
- Prepared the schematic for preliminary PCB layout, with electrode protection and hardware safety validation remaining.
  
### YYYY-MM-DD
Describe what you worked on, what was completed, any problems you encountered, and what you plan to work on next.

## Project Files
<img width="1278" height="707" alt="image" src="https://github.com/user-attachments/assets/f2c33960-5af1-418e-9c8b-72b6acf90280" />
<img width="1170" height="613" alt="image" src="https://github.com/user-attachments/assets/e1739175-cf30-4bf7-b599-e31aeefbdc55" />
<img width="743" height="852" alt="image" src="https://github.com/user-attachments/assets/93c8543b-7863-4a64-9151-6bd34361f7dc" />

pcb progress so far!
<img width="452" height="400" alt="image" src="https://github.com/user-attachments/assets/d79ea757-c4ee-46db-9937-2aa8b67debfe" />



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
