<div align="center">

# Jose Antony

<img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&weight=500&size=22&pause=1000&color=2F81F7&center=true&vCenter=true&width=650&lines=Building+Agentic+AI+Systems;Voice+Agents+%7C+Tool+Use+%7C+Memory+%7C+Orchestration;Data+Integration+%7C+MDM+%7C+Automation" alt="Typing SVG" />

</div>

---

## About

2+ years building data management and integration solutions across banking,
insurance, retail and government domains. Experience spanning data
integration, master data management, workflow automation, and BI. Currently
pursuing an MCA.

- 🤖 Building agentic AI systems: voice agents with long-term memory, tool use and background worker orchestration
- 🔭 Building a data integration platform for a government data programme
- 🌱 Pursuing an MCA alongside client delivery work
- 💬 Ask me about AI agents, Informatica, Dataverse/Power Platform, or building data pipelines

---

## AI Engineering

**What I've built**

- 🎙️ **Real-time voice agent, end to end:** built Echo's full loop of listening, reasoning, tool use and speech. It handles pauses and interruptions, and it filters out its own voice.
- 🧠 **Persistent memory:** long-term facts, conversation diaries and crash recovery, so a broken conversation resumes where it stopped.
- 🛠️ **Multi-agent job system:** a voice-controlled orchestrator that starts background AI worker agents. It uses approval gates enforced in code, live status, mid-job questions, stop controls, and file-changing workers that pull the repo and ask before they push.
- ✅ **Grounded answers:** truth rules so the agent states only what its tools verified, and flags old news as old.
- ⚡ **Latency and cost tuning:** the next sentence is generated while the first plays, and each turn loads less context.
- 🌐 **Always-on deployment:** runs hidden at sign-in, restarts on crash, and is reachable from my phone over a private Tailscale network.
- 🔒 **Local-first by design:** on-device neural voice and local memory, with nothing sent to third parties.

**Projects**

- **Echo: a voice-first AI agent.** A real-time assistant that runs on my own machine and works from desktop and phone. Long-term memory carries across conversations. Answers come from live tools instead of guesses. A job system hands longer work to background AI agents, with approval gates and live status on screen. React, Three.js/GLSL, a local Node bridge and an on-device neural voice. *(private)*
- [Scribe](https://github.com/jose-antony-02/Scribe): a local-first meeting agent. It records, transcribes with Whisper and turns the call into clear notes. No bot joins the meeting and nothing leaves the machine.
- [Control Room](https://github.com/jose-antony-02/control-room): a zero-install Windows health dashboard that explains what the PC is doing in plain language.
- [Echo Reminders](https://github.com/jose-antony-02/Echo-Reminders): a Windows reminder app that keeps nudging until the task is closed.
- [FocusGuard](https://github.com/jose-antony-02/FocusGuard): an Android app that enforces focus time with Device Admin and Accessibility Service.
- [Notes](https://github.com/jose-antony-02/Notes): engineering write-ups from real projects, written so I can explain every decision.

---

## Data & Platform Work

**Data integration platform (current)**

- Ingestion pipelines from REST APIs and databases into pre-bronze, bronze and silver layers on Hive / Iceberg
- One metadata-driven pattern for every table: a control table drives the run settings
- History kept in the silver layer (SCD Type 2), with data quality rules built as reusable checks
- Orchestrated workflows with failure reports and a full audit trail

**Master data management on Microsoft Dataverse**

- Automated creation and validation of product master records through the Dataverse Web API, using Python
- Designed a flexible product data model, so new attributes can be added per brand without schema changes
- Built custom row-level access control, enforced server-side by a Dataverse plugin
- Multi-stage approval workflows with Power Automate, and handover documentation for the client team

---

## What I Work With

**AI & Agents**

![Agent Orchestration](https://img.shields.io/badge/Agent_Orchestration-8A2BE2?style=for-the-badge&logoColor=white)
![Tool Use](https://img.shields.io/badge/LLM_Tool_Use-8A2BE2?style=for-the-badge&logoColor=white)
![Memory](https://img.shields.io/badge/Long--term_Memory-8A2BE2?style=for-the-badge&logoColor=white)
![Speech](https://img.shields.io/badge/Speech_%7C_Whisper_%7C_TTS-8A2BE2?style=for-the-badge&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Three.js](https://img.shields.io/badge/Three.js-000000?style=for-the-badge&logo=threedotjs&logoColor=white)

**Data Integration**

![Informatica](https://img.shields.io/badge/Informatica-CC2929?style=for-the-badge&logoColor=white)
![CDI](https://img.shields.io/badge/CDI-CC2929?style=for-the-badge&logoColor=white)
![CDQ](https://img.shields.io/badge/CDQ-CC2929?style=for-the-badge&logoColor=white)
![CDGC](https://img.shields.io/badge/CDGC-CC2929?style=for-the-badge&logoColor=white)
![CAI](https://img.shields.io/badge/CAI-CC2929?style=for-the-badge&logoColor=white)
![MDM C360](https://img.shields.io/badge/MDM_C360-CC2929?style=for-the-badge&logoColor=white)
![IDQ](https://img.shields.io/badge/Data_Engineering_%7C_IDQ-CC2929?style=for-the-badge&logoColor=white)

**Cloud & Data**

![Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![Microsoft Fabric](https://img.shields.io/badge/Microsoft_Fabric-1F6FEB?style=for-the-badge&logoColor=white)
![Hive](https://img.shields.io/badge/Hive-FDEE21?style=for-the-badge&logo=apachehive&logoColor=black)
![Iceberg](https://img.shields.io/badge/Iceberg-2C5BB4?style=for-the-badge&logoColor=white)
![Spark](https://img.shields.io/badge/Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)

**Low-code**

![Power Apps](https://img.shields.io/badge/Power_Apps-742774?style=for-the-badge&logo=powerapps&logoColor=white)
![Power Automate](https://img.shields.io/badge/Power_Automate-0066FF?style=for-the-badge&logo=powerautomate&logoColor=white)
![Dataverse](https://img.shields.io/badge/Dataverse-2266E3?style=for-the-badge&logoColor=white)

**BI**

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

**Languages**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![C#](https://img.shields.io/badge/C%23-239120?style=for-the-badge&logo=csharp&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logoColor=white)

**Tools**

![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

---

## Certifications

<div align="center">

![CDI](https://img.shields.io/badge/Informatica-CDI_Implementation_Practitioner-CC2929?style=flat-square)
![CDQ](https://img.shields.io/badge/Informatica-CDQ_Practitioner-CC2929?style=flat-square)
![CDGC](https://img.shields.io/badge/Informatica-CDGC_Implementation_Practitioner-CC2929?style=flat-square)
![CAI](https://img.shields.io/badge/Informatica-CAI_Practitioner-CC2929?style=flat-square)
![MDM C360](https://img.shields.io/badge/Informatica-MDM_C360_Implementation_Practitioner-CC2929?style=flat-square)
![PL-300](https://img.shields.io/badge/Microsoft-PL--300_Power_BI_Data_Analyst-F2C811?style=flat-square)

</div>

---

## Connect

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jose-antony2/)
[![Gmail](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:joseasmino23@gmail.com)

</div>
