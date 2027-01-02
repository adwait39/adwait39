<picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><img src="assets/banner-light.svg" width="100%" alt="Adwait Desai, Software and AI Engineer. M.S. CS at CU Boulder, graduating May 2027."></picture>

I'm an AI Engineer Intern at C-Suite Comp, working on data pipelines and LLM features. In my own projects I care most about one question: how do you know the AI is right?

**[LinkedIn](https://linkedin.com/in/adwaitpdesai)** &nbsp;·&nbsp; **[Email](mailto:adwaitd393@gmail.com)**

## Projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/adwait39/frontdoor"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/frontdoor-dark.svg"><img src="assets/frontdoor-light.svg" width="100%" alt="Front Door"></picture></a>
<h3><a href="https://github.com/adwait39/frontdoor">Front Door</a></h3>
<p>After-hours voice and text agent for shelters. It can't promise a bed unless a fresh record says there is one. Passed 20 of 20 scripted calls and made no false promises in 20 attempts to trick it.</p>
<p><sub>Python · FastAPI · LLM agents · Whisper · evals</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/adwait39/drift-detection-adwait"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/drift-dark.svg"><img src="assets/drift-light.svg" width="100%" alt="Data Drift Detection"></picture></a>
<h3><a href="https://github.com/adwait39/drift-detection-adwait">Data Drift Detection</a></h3>
<p>Finds out when new text data stops looking like the data a model was trained on. Uploads are queued, and workers score semantic, topic, lexical and out-of-distribution drift.</p>
<p><sub>Python · FastAPI · Pub/Sub · MinIO · PostgreSQL</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/adwait39/Music-separation-as-a-Service"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/music-dark.svg"><img src="assets/music-light.svg" width="100%" alt="Music Separation as a Service"></picture></a>
<h3><a href="https://github.com/adwait39/Music-separation-as-a-Service">Music Separation as a Service</a></h3>
<p>Upload a song and get back vocals, drums, bass and everything else. A REST API queues jobs for Demucs workers running on Kubernetes.</p>
<p><sub>Python · Flask · Kubernetes · Redis · MinIO</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/adwait39/next-play"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nextplay-dark.svg"><img src="assets/nextplay-light.svg" width="100%" alt="Next Play"></picture></a>
<h3><a href="https://github.com/adwait39/next-play">Next Play</a></h3>
<p>Shared task board with drag and drop, workspaces, roles and assignees. Access rules are enforced in the database. <a href="https://next-play-nine-omega.vercel.app">Live demo</a></p>
<p><sub>TypeScript · React 19 · Supabase · PostgreSQL</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/adwait39/eurosat-competition"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/eurosat-dark.svg"><img src="assets/eurosat-light.svg" width="100%" alt="EuroSAT Competition"></picture></a>
<h3><a href="https://github.com/adwait39/eurosat-competition">EuroSAT Competition</a></h3>
<p>Land cover classification challenge I built for a CU Boulder course: 27,000 satellite patches, 10 classes, a baseline to beat, and a submission checker.</p>
<p><sub>Python · MATLAB · NumPy · scikit-learn</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/iamtanay7/ai-resume-screener"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/talent-dark.svg"><img src="assets/talent-light.svg" width="100%" alt="AI Talent Screening"></picture></a>
<h3><a href="https://github.com/iamtanay7/ai-resume-screener">AI Talent Screening</a></h3>
<p>Team of five. Ranks resumes against a job and tells the recruiter why. I built the explanation service, the recruiter dashboard and candidate emails.</p>
<p><sub>Python · FastAPI · Gemini · Next.js · Google Cloud</sub></p>
</td>
</tr>
</table>

## How I build AI

A model can sound right and be wrong. I design for that, and you can check each of these in the code.

| What I do | Where you can see it | Related research |
|---|---|---|
| **Put the guarantee in code, not the prompt** | My agent never sees a raw bed count. [The store](https://github.com/adwait39/frontdoor/blob/main/src/resources/store.py) hands it an offer it may make, or a refusal. | [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) |
| **Attack it before users do** | [20 attempts](https://github.com/adwait39/frontdoor/blob/main/evals/calls/injection.json) to talk the agent into a false promise. None worked. | Same paper |
| **Let it say "I don't know"** | Stale data counts as unknown, and [fixed rules](https://github.com/adwait39/frontdoor/blob/main/src/agent/escalation.py) bring in a person before the model runs. | [Know Your Limits: Abstention in LLMs](https://arxiv.org/abs/2407.18418) |
| **Measure outcomes, not wording** | [The evals](https://github.com/adwait39/frontdoor/blob/main/evals/run.py) check what the agent did, not how it sounded. Weak scores are published too. | [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685) |
| **Find the real bottleneck** | I timed every step of a voice call, then cut the silence from about 2 seconds to half a second. [Notes](https://github.com/adwait39/frontdoor/blob/main/DECISIONS.md) | My own measurements |
| **Watch for change after launch** | [Five drift checks](https://github.com/adwait39/drift-detection-adwait/blob/main/workers/drift_detection.py) show when new data no longer matches the training data. | [Failing Loudly: Detecting Dataset Shift](https://arxiv.org/abs/1810.11953) |

## How I work

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/milestones-dark.svg"><img src="assets/milestones-light.svg" width="100%" alt="Step chart: 32 milestones delivered in 10 weeks across five projects, at least one every week"></picture>

## Experience

**Hewlett Packard Enterprise** · Software Engineer, Industry Capstone · *Sept 2026 to Present*<br>
Designing the disk management screens for a web portal that brings NonStop system administration into the browser.

**C-Suite Comp** · AI Engineer Intern · *Jul 2026 to Present*<br>
Building data pipelines and AI features on Google Cloud that turn public SEC filings into searchable data.

**CU Boulder** · Graduate Teaching Assistant, Remote Sensing · *Aug 2026 to Present*<br>
Built the course's land cover classification competition: 27,000 satellite images, 10 classes, a baseline to beat and a submission checker.

**CU Boulder** · Graduate Research Assistant · *May 2026 to Aug 2026*<br>
Built a dividend forecasting service covering 340 companies, with 83% accuracy on declaration dates.

**Techpeek** · Full Stack Engineer Intern · *Sept 2024 to Jan 2025*<br>
Designed subscriptions and usage billing for an AI product: 25 REST APIs, load-tested to 300 requests/second.

## Tools I use

| | |
|---|---|
| **Languages** | Python, TypeScript, JavaScript, Java, C++, Go, SQL |
| **AI** | LLM agents, RAG, evals, MCP, FAISS, PyTorch, scikit-learn |
| **Backend and web** | FastAPI, Node.js, Express, React, PostgreSQL, MongoDB, Redis |
| **Cloud** | GCP, AWS, Docker, Kubernetes, Terraform, CI/CD |

## Recognition

- Finalist, Google Colorado Impact Hackathon (2026)
- Top 5, AWS GameDay (2026)
- 3rd place, PICT Hackathon (2025)
- 2 international publications, including the Journal of Scientific Computing

---

<sub>Project ideas are mine or my teams', except where a README says a project began as coursework or a challenge. I used AI assistance to write this page, and its design is inspired by other GitHub profiles.</sub>
