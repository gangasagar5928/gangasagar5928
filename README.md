# Aman Kumar Singh

**B.Tech in Electrical & Electronics Engineering** · Galgotias College of Engineering & Technology (AKTU, Expected 2029)  
Greater Noida / Delhi NCR, India · Founder, [Fauji Niwas](https://faujiniwas.web.app) & [ScrapMandi](https://scrapmandi5928.firebaseapp.com)

[Resume (PDF)](https://gangasagar5928.github.io/Aman_Kumar_Singh_Resume.pdf) · [Engineering Portfolio](https://gangasagar5928.github.io/) · [3D Portfolio](https://gangasagar-portfolio.web.app/) · [LinkedIn](https://www.linkedin.com/in/gangasagar5928/) · [Email](mailto:singhamankumar.5928@gmail.com)

---

### Summary

Electrical & Electronics Engineering undergraduate focused on **fail-closed embedded hardware security**, **real-time digital signal processing**, **on-device AI inference**, and **full-stack production systems**.

* **Hardware & Embedded Security:** Designing physical interlocks and cryptographic roots-of-trust (`ATECC608A/B`, `ESP32`, `STM32`, `FreeRTOS`) where compromised firmware cannot bypass hardware safety boundaries.
* **Production Software:** Built and deployed commercial web and mobile platforms ([Fauji Niwas](https://faujiniwas.web.app), [ScrapMandi](https://scrapmandi5928.firebaseapp.com)) and offline Android applications (`Kotlin`, `Flutter`, `C++ FFI`).
* **Credentials:** 4 drafted patent specifications (filing in progress), NCC Air Wing `'A'` Certificate (Grade `'AYE'`, Ministry of Defence), MathWorks Core MATLAB Skills.

---

### Patent Applications (Drafted — Filing in Progress)

| Invention | Technical Scope & Mechanism | Hardware / Stack | Reference |
|:---|:---|:---|:---|
| **BioTrust-Pulse** | Fail-closed medical biometric apparatus gating optical sensor power via physical and cryptographic hardware roots-of-trust (`<10.1 ms` load-switch cutoff on tamper or auth failure) | `ESP32` · `ATECC608A` (`ECDSA P-256`) · `TI TPS22919` | [Overview](https://gangasagar5928.github.io/about.html#biotrust-pulse) |
| **VOUCH & Sentry-BMS** | Hardware-enforced 48V lithium battery safety lock and anti-relay dual-auth access interlock requiring simultaneous cryptographic attestation, physical tamper check, and hardware watchdog pulse | `ATECC608B` · `74LVC1G123GW` · `KiCad 10` · `AIS-156` | [Overview](https://gangasagar5928.github.io/about.html) |
| **RadZero Space AI (`ZOG-AI`)** | Physics-aware SEU radiation fault containment and `<1 ms` in-situ CUDA memory healing runtime for spacecraft ADCS neural controllers without rebooting (`52/52` tests passing) | `Python` · `PyTorch` · `CUDA` · `IEEE-754` | [Repository](https://github.com/gangasagar5928/ZOG-AI) |
| **Agastya Galvanic System** | Lithium-free earthen primary galvanic stack with sub-volt synchronous boost converter (`<0.9 V` cold-start, regulated `5.0 V ± 2%` rail) powering off-grid sensors and micro-electrolysis | `Power Electronics` · `Zn/CuSO4/Cu` · `Python` | [Repository](https://github.com/gangasagar5928/agastya-galvanic-system) |

---

### Selected Engineering Projects

| Project | Summary & Measured Outcomes | Stack | Links |
|:---|:---|:---|:---|
| **Fauji Niwas** | Zero-brokerage housing and transit network serving Armed Forces personnel across `62+` cantonment zones with client-side `AES-256-GCM` + `RSA-OAEP` encryption (zero-PII server exposure) | `React 19` · `Vite` · `Firebase` · `Flutter` | [Live App](https://faujiniwas.web.app) · [Repo](https://github.com/gangasagar5928/faujiniwas) |
| **ScrapMandi** | B2B industrial scrap exchange (`7,000+` LOC across `39` components) with Cloud Functions Razorpay escrow verification, Firestore RBAC, and companion multi-ABI Flutter Android app | `React 18` · `Firebase` · `Razorpay` · `Flutter` | [Live App](https://scrapmandi5928.firebaseapp.com) · [Repo](https://github.com/gangasagar5928/ScrapMandi) |
| **FrostCapsule** | Privacy-first Android Sound Capsule tracking native `MediaSession` + KDE Connect laptop playback with zero polling (`NotificationListenerService`), `Room` SQLite, and Android 13+ AGSL shaders | `Kotlin` · `Jetpack Compose` · `AGSL` · `Room` | [Repo](https://github.com/gangasagar5928/FrostCapsule) |
| **NIRDHVANI** | Tactical throat-contact piezo active noise cancellation system for `120 dB+` environments using dual-core `FreeRTOS`, NLMS adaptive filtering, and TinyML tuning (`<4 ms` latency, BOM `< ₹780`) | `ESP32` · `STM32` · `C/C++` · `TinyML` | [Repo](https://github.com/gangasagar5928/NIRDHVANI) |
| **VARUNA-SDS** | Software-defined subsea acoustic waveform synthesizer generating `10–100 kHz` LFM chirp sweeps via DMA-driven DAC with `7.6 cm` range resolution for AUVs | `STM32` · `ESP32` · `DMA/DAC` · `Python` | [Repo](https://github.com/gangasagar5928/VARUNA-SDS) |
| **Eloqui** | 100% offline IELTS/English speaking coach running `whisper.cpp`, `llama.cpp`, and `Piper TTS` sequentially via `dart:ffi` C++ bindings (`<1.2 GB` peak RAM) | `Flutter` · `Dart` · `C++ FFI` · `llama.cpp` | [Repo](https://github.com/gangasagar5928/Eloqui) |
| **Dharma Daily** | Offline Android Vedic Panchang and sacred scripture reader implementing astronomical Drik calculations and a `360 KB+` verified offline corpus | `Flutter` · `Dart` · `Android` | [Repo](https://github.com/gangasagar5928/Dharma-Daily) |
| **CampusMate AI** | Autonomous academic and placement twin agent built on Fetch.ai `uAgents` (`ACP 0.3.0`) combining AKTU curriculum RAG with company-specific interview drills (`29/29` tests passing) | `Python` · `Fetch.ai uAgents` · `ACP 0.3.0` | [Repo](https://github.com/gangasagar5928/Campus_Mate-AI) |
| **SkyGuard AI** | Real-time weather station anomaly detection and predictive maintenance pipeline pairing a 5-model `scikit-learn` / FastAPI backend with `ESP32/C99` telemetry (team project) | `Python 3.12` · `FastAPI` · `scikit-learn` · `C99` | [Repo](https://github.com/Priyanshu9040/Skyguard-AI) |

<details>
<summary>Additional Research, Campus Platforms &amp; Certifications</summary>

* **NVIDIA 6G Research Lab** *(Private R&D — [Overview](https://gangasagar5928.github.io/about.html#nvidia-6g-lab))*: Independent CPU-only 5G/6G baseband PHY simulator (`QAM`, `OFDM`, `2x2 MIMO`, `LS/LMMSE` estimation, RF sync) cross-validated against NVIDIA Sionna (`79` tests passing).
* **Scriptus PR Club** ([Repo](https://github.com/gangasagar5928/scriptus-pr-club) · [Live](https://club.scriptus-gcet.workers.dev)): Official `Next.js 14` + Cloudflare Workers site for GCET's Public Relations Club.
* **GEI Campus Resource & Event Portal** ([Repo](https://github.com/gangasagar5928/GEI-Portal-Campus-Resource-Event-Management)): Institutional platform managing requisitions and event scheduling across `21` Student Council clubs.
* **Certifications:** NCC Air Wing `'A'` Certificate (Grade `'AYE'`) · MathWorks Core MATLAB Skills & MATLAB Onramp · Cisco Introduction to Cybersecurity · Deloitte Cyber Job Simulation (Forage) · EE Times Future of Chiplets · GeeksforGeeks Computer Fundamentals.

</details>

---

### Technical Skills

| Domain | Technologies |
|:---|:---|
| **Embedded & Hardware** | `C` · `C++` · `FreeRTOS` · `ESP32` · `STM32` · `DMA / ADC / DAC / PWM` · `KiCad 10` · `LTspice` · `PlatformIO` · `MATLAB / Simulink` |
| **Security & Cryptography** | `ATECC608A/B` · `ECDSA / ECDH P-256` · `AES-256-GCM` · `RSA-OAEP / RSA-PSS 3072` · `Secure Boot v2` · `Hardware Watchdogs` · `STRIDE` |
| **Signal Processing & AI** | `DSP (NLMS, LFM)` · `TinyML` · `PyTorch` · `CUDA` · `llama.cpp` · `whisper.cpp` · `Piper TTS` · `scikit-learn` · `NVIDIA Sionna` |
| **Software & Cloud** | `Kotlin` · `Jetpack Compose` · `AGSL` · `Flutter / Dart` · `React 19` · `Next.js 14` · `TypeScript` · `FastAPI` · `Firebase` · `Cloudflare Workers` |

---

### GitHub Activity

<div align="center">
  <img src="assets/telemetry-card.svg" width="100%" alt="GitHub Overview and Recent Repositories" />
</div>

<br />

<div align="center">
  <img src="profile-summary-card-output/github_dark/0-profile-details.svg" width="66%" alt="12-Month Contribution Timeline" />
  <img src="profile-summary-card-output/github_dark/2-most-commit-language.svg" width="32%" alt="Top Languages by Commit" />
</div>
