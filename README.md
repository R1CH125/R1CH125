<picture>
  <source media="(max-width: 600px)" srcset="assets/profile/intro-mobile-v3.svg">
  <img src="assets/profile/intro-v3.svg" width="100%" alt="Richard Pham. Project Manager of 4pointO and full-stack engineer, Software Engineering at San José State University.">
</picture>

<p align="center">
  <a href="https://4point-o.vercel.app"><img src="assets/profile/btn-4pointo.svg" height="44" alt="Try 4pointO"></a>
  <a href="https://likehome-cyan.vercel.app"><img src="assets/profile/btn-live.svg" height="44" alt="CheckInn live demo"></a>
  <a href="https://www.linkedin.com/in/richard-pham-07a52130a"><img src="assets/profile/btn-linkedin.svg" height="44" alt="LinkedIn"></a>
  <picture><img src="assets/profile/btn-sjsu.svg" height="44" alt="San José State University, Software Engineering"></picture>
</p>

I'm **Richard**, a Software Engineering student at **San José State University**. I like owning a product end to end, from the database and APIs all the way up to the screen people actually tap. Right now I'm the **project manager of 4pointO** at SJSU's Applied Software Engineering Club (ASE), working with a team of 7 developers toward our public launch. Before that I was **tech lead and full-stack developer for InnSight**, the team behind CheckInn.

## Flagship: 4pointO

<a href="https://4point-o.vercel.app">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/profile/4pointo-mobile.svg">
    <img src="assets/profile/4pointo.svg" width="100%" alt="4pointO: a webOS for SJSU students, launching soon, built by a team of 7 developers in SJSU's Applied Software Engineering Club. Richard is the project manager.">
  </picture>
</a>

**4pointO is a webOS for SJSU students.** Grades, classes, professor reviews and syllabi live as widgets and apps on one desktop that runs in the browser and installs on a phone. It's built by a team of 7 student developers in SJSU's Applied Software Engineering Club.

**What we've shipped so far**

- **The desktop:** the OS shell, movable widgets, real app windows, a day and night wallpaper, a lock screen and a phone layout with sheets and a tab bar
- **Installable app:** manifest, service worker, offline notice, home-screen shortcuts and a due-today badge on the icon
- **Canvas import:** assignments from the Canvas calendar, and grades from a Canvas screenshot read in the browser with OCR, or from a transcript PDF
- **Syllabus drop:** drag a syllabus PDF onto the desktop to get its grading breakdown and every due date, plus the score each final needs
- **Morning reminders:** a daily push of what's due, backed by owner-only row-level security in Postgres
- **First-run tour** and setup that walks a new student through classes, grades and reminders
- **CI:** lint, types, unit tests and Playwright browser tests on a laptop and a phone screen for every pull request

**My role:** as project manager I plan the sprints, break features into issues, and review and merge the team's pull requests. I also write code alongside everyone else, mostly on the desktop shell, the installable app and the Canvas and reminder features.

**Stack:** Next.js 16 · React 19 · TypeScript · Supabase · PostgreSQL · Tailwind 4 · Vitest · Playwright · Vercel

**[Try 4pointO →](https://4point-o.vercel.app)** · **[Source →](https://github.com/Applied-Software-Engineering-Club/4pointO)**

## Also shipped: CheckInn by InnSight

<a href="https://likehome-cyan.vercel.app">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/profile/checkinn-mobile.svg">
    <img src="assets/profile/checkinn.svg" width="100%" alt="CheckInn by team InnSight: a live hotel search and booking app. Built with Next.js, Supabase, Stripe and LiteAPI.">
  </picture>
</a>

CheckInn is a hotel search and booking web app that our team of SJSU students took from idea to a live site. I led the development team and worked across the whole stack.

- **Live search:** real hotel rates by destination, dates and guests through LiteAPI, with an interactive Leaflet + CARTO map
- **Real booking flow:** Supabase auth, Postgres reservations with overlap protection, and Stripe Checkout confirmed by verified webhooks
- **Manage your trip:** date and room changes, cancellations with partial refunds, and a rewards program with points toward free stays
- **Built to hold up:** SQL integration tests on real migrations, mutation testing and CI on every push

**Stack:** Next.js · React · TypeScript · Supabase · PostgreSQL · Stripe · LiteAPI · Leaflet · Vercel

**[Try the live demo →](https://likehome-cyan.vercel.app)** (the source repo is private, happy to walk through it)

## More things I've built

<p align="center">
  <a href="https://github.com/R1CH125/GlobalCrisisSignalAgent"><img src="assets/profile/card-crisis-v3.svg" width="32%" alt="Global Crisis Signal Agent: humanitarian early-warning prototype."></a>
  <a href="https://github.com/R1CH125/threadsafe-architecture-portfolio"><img src="assets/profile/card-threadsafe-v3.svg" width="32%" alt="ThreadSafe: end-to-end encrypted messaging architecture."></a>
  <a href="https://github.com/R1CH125/rapidrelief-architecture-portfolio"><img src="assets/profile/card-rapidrelief-v3.svg" width="32%" alt="RapidRelief: emergency message triage."></a>
</p>

<details>
<summary><b>What I did on each one</b></summary>
<br>

**[Global Crisis Signal Agent](https://github.com/R1CH125/GlobalCrisisSignalAgent)** · built at the NVIDIA Hackathon at SJSU<br>
A humanitarian early-warning prototype that pulls social, news and environmental signals into crisis scores and dashboard alerts. I co-developed the backend ingestion and processing, connected the APIs to the dashboard, and helped with anomaly detection and scoring.<br>
<sub>Python · Flask · REST APIs · Nemotron inference with a local fallback</sub>

**[ThreadSafe](https://github.com/R1CH125/threadsafe-architecture-portfolio)** · end-to-end encrypted messaging<br>
I designed the three-server architecture, defined how the frontend and backend talk to each other, and planned message routing, key management and authentication. [Team source](https://github.com/joshtnguyen/ThreadSafe)<br>
<sub>Python · Flask · Docker · ECC and AES-256 planning</sub>

**[RapidRelief](https://github.com/R1CH125/rapidrelief-architecture-portfolio)** · emergency message triage<br>
Classifies incoming messages by urgency so dispatchers see the most important ones first. I designed the message processing and AI classification data flow and planned the frontend/backend integration. [Team source](https://github.com/ayyc808/PriorityMsgAI)<br>
<sub>Python · FastAPI · React · RoBERTa · scikit-learn</sub>

</details>

## Toolbox

<p align="center">
  <picture>
    <img src="https://skillicons.dev/icons?i=ts,js,py,react,nextjs,nodejs,tailwind,supabase,postgres,flask,fastapi,docker,vercel,githubactions,vitest,git,figma&perline=17&theme=dark" alt="TypeScript, JavaScript, Python, React, Next.js, Node.js, Tailwind, Supabase, PostgreSQL, Flask, FastAPI, Docker, Vercel, GitHub Actions, Vitest, Git, Figma">
  </picture>
</p>

<a href="https://www.linkedin.com/in/richard-pham-07a52130a">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/profile/connect-mobile.svg">
    <img src="assets/profile/connect.svg" width="100%" alt="Let's build something. Connect with Richard Pham on LinkedIn.">
  </picture>
</a>
