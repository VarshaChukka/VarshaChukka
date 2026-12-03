<picture>
  <source media="(max-width: 600px)" srcset="./assets/hero-mobile.svg">
  <img src="./assets/hero.svg" width="100%" alt="Your Name: Computer Science (AI and ML) student at SR University. AI/ML developer, Python and Java developer, building intelligent applications.">
</picture>



<p align="center"><img src="./assets/divider.svg" width="100%" alt=""></p>

<h2><picture><source media="(max-width: 600px)" srcset="./assets/h-about-mobile.svg"><img src="./assets/h-about.svg" width="100%" alt="About me"></picture></h2>

I'm a Computer Science and Engineering student specialising in **AI & ML** at SR University (2023–2027, CGPA 8.8).

I like projects where a model has to do something you can actually see or use: turning a sentence into a signing 3D avatar, working out why a database query is slow, or comparing networks on MRI scans. I enjoy the full-stack side too, from REST APIs and authentication to tests and deployment.

Right now I'm interning in web development at Quantumnique Solutions and helping fellow undergraduates debug their way through programming as a teaching assistant.

<p align="center"><img src="./assets/divider.svg" width="100%" alt=""></p>

<h2><picture><source media="(max-width: 600px)" srcset="./assets/h-toolkit-mobile.svg"><img src="./assets/h-toolkit.svg" width="100%" alt="My toolkit"></picture></h2>

**Programming languages**

<p>
<img src="./assets/chip-java.svg" height="34" alt="Java">
<img src="./assets/chip-python.svg" height="34" alt="Python">
<img src="./assets/chip-javascript.svg" height="34" alt="JavaScript">
<img src="./assets/chip-sql.svg" height="34" alt="SQL">
<img src="./assets/chip-bash.svg" height="34" alt="Bash">
</p>

**AI and machine learning**

<p>
<img src="./assets/chip-machine-learning.svg" height="34" alt="Machine Learning">
<img src="./assets/chip-deep-learning.svg" height="34" alt="Deep Learning">
<img src="./assets/chip-reinforcement-learning.svg" height="34" alt="Reinforcement Learning">
<img src="./assets/chip-nlp.svg" height="34" alt="NLP">
<img src="./assets/chip-pytorch.svg" height="34" alt="PyTorch">
<img src="./assets/chip-tensorflow.svg" height="34" alt="TensorFlow">
<img src="./assets/chip-keras.svg" height="34" alt="Keras">
</p>

**Generative AI**

<p>
<img src="./assets/chip-generative-ai.svg" height="34" alt="Generative AI">
<img src="./assets/chip-hugging-face.svg" height="34" alt="Hugging Face">
<img src="./assets/chip-transformers.svg" height="34" alt="Transformers">
<img src="./assets/chip-langchain.svg" height="34" alt="LangChain">
<img src="./assets/chip-langgraph.svg" height="34" alt="LangGraph">
<img src="./assets/chip-groq.svg" height="34" alt="Groq">
</p>

**Web development**

<p>
<img src="./assets/chip-html.svg" height="34" alt="HTML">
<img src="./assets/chip-css.svg" height="34" alt="CSS">
<img src="./assets/chip-react.svg" height="34" alt="React">
<img src="./assets/chip-node-js.svg" height="34" alt="Node.js">
<img src="./assets/chip-express.svg" height="34" alt="Express">
<img src="./assets/chip-fastapi.svg" height="34" alt="FastAPI">
<img src="./assets/chip-three-js.svg" height="34" alt="Three.js">
</p>

**Databases**

<p>
<img src="./assets/chip-mongodb-atlas.svg" height="34" alt="MongoDB Atlas">
<img src="./assets/chip-postgresql.svg" height="34" alt="PostgreSQL">
</p>

**Tools and platforms**

<p>
<img src="./assets/chip-git.svg" height="34" alt="Git">
<img src="./assets/chip-github.svg" height="34" alt="GitHub">
<img src="./assets/chip-linux.svg" height="34" alt="Linux">
<img src="./assets/chip-docker.svg" height="34" alt="Docker">
<img src="./assets/chip-kubernetes.svg" height="34" alt="Kubernetes">
<img src="./assets/chip-aws.svg" height="34" alt="AWS">
<img src="./assets/chip-vercel.svg" height="34" alt="Vercel">
<img src="./assets/chip-render.svg" height="34" alt="Render">
<img src="./assets/chip-vitest.svg" height="34" alt="Vitest">
</p>

**Foundations** &nbsp; Data Structures and Algorithms · Operating Systems · DBMS · Computer Networks

**Networking** &nbsp; Routing and Switching · VLANs · Subnetting · Network Security · Enterprise Network Automation

<p align="center"><img src="./assets/divider.svg" width="100%" alt=""></p>

<h2><picture><source media="(max-width: 600px)" srcset="./assets/h-work-mobile.svg"><img src="./assets/h-work.svg" width="100%" alt="Selected work"></picture></h2>

<picture><source media="(max-width: 600px)" srcset="./assets/p-motion-mobile.svg"><img src="./assets/p-motion.svg" width="100%" alt="Motion-S: text to 3D sign language motion"></picture>

A full-stack AI app that turns text into real-time 3D sign language animation.

- I built a Transformer encoder–decoder (positional encoding, attention) that generates motion token sequences from text.
- I engineered the data pipeline: tokenization, vocabulary mapping and padding to 4800 tokens, giving `[B, 4800, 513]` tensors for GPU training.
- I mapped predicted tokens to skeletal joint positions to animate a Three.js avatar, and deployed the app.

<sub>Python · PyTorch · Transformers · NLP · FastAPI · React · Three.js</sub>

<br>

<picture><source media="(max-width: 600px)" srcset="./assets/p-sql-mobile.svg"><img src="./assets/p-sql.svg" width="100%" alt="Agentic AI system for SQL query debugging and optimization"></picture>

An agent that debugs and optimizes SQL through autonomous think → act → observe cycles.

- I designed a multi-tool pipeline that detects sequential scans, missing indexes and inefficient joins.
- I added PostgreSQL schema introspection, so the agent reads live table structures before writing SQL.
- I integrated a Groq LLM through LangChain for plain-language explanations and optimized rewrites.

<sub>FastAPI · PostgreSQL · LangGraph · LangChain · Groq</sub>

<br>

<picture><source media="(max-width: 600px)" srcset="./assets/p-brain-mobile.svg"><img src="./assets/p-brain.svg" width="100%" alt="Brain tumor classification using deep learning"></picture>

Research internship work at SR University under Prof. Sallauddin Md: MRI-based brain tumor classification.

- I engineered and benchmarked four architectures: CNN, VGG15, MobileNetV2 and ResNet50.
- I reached **88.8% test accuracy**, with precision, recall and F1 of about 0.88 across all classes.
- I applied transfer learning with VGG15 and MobileNetV2, and analysed the trade-off between accuracy and compute cost.

<sub>Python · TensorFlow · Keras</sub>

<br>

<picture><source media="(max-width: 600px)" srcset="./assets/p-skill-mobile.svg"><img src="./assets/p-skill.svg" width="100%" alt="Skill gap analyzer using reinforcement learning"></picture>

A system for personalised skill gap analysis and course recommendation.

- I used Q-learning to model changing learning paths and optimize course order.
- I designed a reward mechanism that aims to shrink skill gaps and improve learning efficiency.
- I analysed training through reward trends and gap metrics across episodes.

<sub>Python · Q-Learning</sub>

<p align="center"><img src="./assets/divider.svg" width="100%" alt=""></p>

<h2><picture><source media="(max-width: 600px)" srcset="./assets/h-experience-mobile.svg"><img src="./assets/h-experience.svg" width="100%" alt="Experience"></picture></h2>

### Software Development Intern, Web
**Quantumnique Solutions Pvt. Ltd.** &nbsp;·&nbsp; <sub>AUG 2025 – PRESENT</sub>

On **StudySpot**, a study space availability platform:
- Built JWT/bcrypt authentication with role-based access control and hashed, single-use moderator invite tokens.
- Developed REST APIs with fresh/stale report logic, pagination and multi-filter search.
- Deployed on Vercel, Render and MongoDB Atlas, and wrote 58 automated tests.

<sub>React · Node.js · Express · MongoDB Atlas · JWT · Vitest · Supertest · Git</sub>

### Undergraduate Teaching Assistant
**SR University** &nbsp;·&nbsp; <sub>AUG 2025 – PRESENT</sub>

Mentor undergraduates in programming, debugging and problem solving, and support lab sessions with implementation and troubleshooting.

### Research Intern
**SR University**, under Prof. Sallauddin Md &nbsp;·&nbsp; <sub>MAY 2025 – OCT 2025</sub>

Deep learning for MRI brain tumor classification (project 03 above). <sub>Python · TensorFlow · Keras</sub>

<p align="center"><img src="./assets/divider.svg" width="100%" alt=""></p>

<h2><picture><source media="(max-width: 600px)" srcset="./assets/h-recognition-mobile.svg"><img src="./assets/h-recognition.svg" width="100%" alt="Beyond the code: achievements, certifications and leadership"></picture></h2>

### Hackathons
🌿 &nbsp;**Smart India Hackathon 2024, Level 1 Winner**<br>
Developed an Ayurvedic Plant web application for medicinal plant awareness.

🧭 &nbsp;**Smart India Hackathon 2025, Level 1 Winner**<br>
Built TouristA, a tourism platform with recommendation features.

### Certifications
- CCNA: Enterprise Networking, Security, and Automation
- CCNA: Switching, Routing, and Wireless Essentials
- Microsoft Azure AI Fundamentals
- Introduction to Cyber Security

### Community
| Role | Where | When |
|:--|:--|:--|
| Awards Head | SR Mock United Nations | 2025 |
| Event Organizer | MathWorks / Genesis / Nutanix | 2025 |
| Membership Head | Cyber Security Club | 2024–2025 |
| Volunteer | National Service Scheme | 2024 |

<p align="center"><img src="./assets/divider.svg" width="100%" alt=""></p>

<h2><picture><source media="(max-width: 600px)" srcset="./assets/h-rhythm-mobile.svg"><img src="./assets/h-rhythm.svg" width="100%" alt="GitHub rhythm"></picture></h2>

<p align="center"><img src="./assets/stats.svg" width="100%" alt="GitHub contributions, current and longest streak, and most used languages"></p>
<p align="center"><img src="./assets/activity.svg" width="100%" alt="GitHub contribution activity over the last 31 days"></p>

<p align="center"><img src="./assets/divider.svg" width="100%" alt=""></p>

<h2><picture><source media="(max-width: 600px)" srcset="./assets/h-connect-mobile.svg"><img src="./assets/h-connect.svg" width="100%" alt="Say hello"></picture></h2>


<p align="center"><img src="./assets/closing.svg" width="100%" alt="Learning in layers, building with care."></p>
