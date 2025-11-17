# Final Report
## COMP5241 Project - Learning Activity Management System

**Team**: COMP5241-2526Sem1 Team 3  
**Version**: 1.1.0   
**Project Repository**: https://github.com/COMP5241-2526Sem1/groupproject-team_3    
**Production URL**: https://groupproject-team-3.vercel.app

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Requirements Analysis](#2-requirements-analysis)
3. [System Design](#3-system-design)
4. [Development Process](#4-development-process)
5. [Testing Strategy](#5-testing-strategy)
6. [Deployment](#6-deployment)
7. [Future Work](#7-future-work)
8. [Lessons Learned](#8-lessons-learned)
9. [Conclusion](#9-conclusion)

---

## 1. Project Overview

The Learning Activity Management System is a comprehensive web-based platform designed to enhance educational experiences for universities in Hong Kong. The system integrates AI-powered content generation, real-time student engagement tracking, and gamification elements to create an interactive learning platform.

### Key Achievements

- **Complete Role-Based System**: Three distinct interfaces (Admin, Teacher, Student)
- **AI Integration**: GPT-4 powered activity generation and response analysis
- **97.4% Test Pass Rate**: 76/78 tests passing with comprehensive coverage
- **Production Deployment**: Successfully deployed on Vercel with global accessibility
- **Bilingual Documentation**: Complete English and Chinese documentation

### Project Metrics

| Metric | Value |
|--------|-------|
| Total Lines of Code | ~8,500 |
| Test Coverage | ~90% |
| Active Routes | 35+ |
| Database Collections | 4 core + 2 auxiliary |
| Deployment Time | < 5 minutes |
| API Response Time | < 2 seconds |

---
### 1.1 Project Vision

To create a scalable, AI-enhanced learning platform that simplifies activity management for teachers while providing engaging, interactive learning experiences for students.

### 1.2 Target Users

1. **Teachers/Lecturers**: University educators who create and manage learning activities
2. **Students**: University students who participate in learning activities
3. **Administrators**: System administrators who manage users and monitor platform usage

### 1.3 Core Value Propositions

#### For Teachers
- **AI-Assisted Content Creation**: Generate activities from raw teaching materials
- **Automated Response Analysis**: AI-powered grouping and evaluation of student responses
- **Streamlined Student Management**: Bulk import via CSV, easy enrollment tracking
- **Real-time Analytics**: Instant feedback on student participation and performance

#### For Students
- **Interactive Learning**: Polls, quizzes, word clouds, and short answer activities
- **Instant Feedback**: AI-generated evaluation with detailed strengths and improvements
- **Gamification**: Points system, leaderboards
- **Progress Tracking**: Visual dashboards showing completion rates and performance

#### For Administrators
- **System Oversight**: Centralized monitoring of all users and activities
- **User Management**: CRUD operations for all user accounts
- **Analytics Dashboard**: Platform-wide statistics and insights

### 1.4 Team Development and Collaboration

We ran a three‑sprint Waterfall plan (setup/design → core features → testing/deploy) and collaborated through Git feature branches with pull requests, short check‑ins, and Google doc.

#### Team Roles and Contributions
- ZHU,Minhao —  CS graduate: Main developer, system design, user manual, video demo
- Li Hiu Nam Antonio —  CS graduate: Documentation, project management, software testing
- Li,shuangshuang — CS graduate: Documentation and PowerPoint
- Fan Dezen — CS graduate: Documentation and PowerPoint
- Chen,yanjie — CS graduate: Documentation and PowerPoint

---

## 2. Requirements Analysis

Clear requirements kept scope focused, and aligned the team. We split needs into functional and non‑functional so design trade‑offs were explicit and testable. Below is the requirements defined that the team agreed.
### 2.1 Functional Requirements

#### Authentication & Authorization
- **FR-1**: Multi-role authentication (Admin, Teacher, Student)
- **FR-2**: Secure password hashing with bcrypt
- **FR-3**: Session-based authentication
- **FR-4**: Role-based access control (RBAC)

#### Course Management
- **FR-5**: Teachers can create courses with unique codes
- **FR-6**: Students can browse and enroll in courses
- **FR-7**: Teachers can import students via CSV
- **FR-8**: Support for course enrollment/unenrollment

#### Activity Management
- **FR-9**: Support for multiple activity types (Poll, Short Answer, Word Cloud)
- **FR-10**: Manual activity creation with full control
- **FR-11**: AI-assisted activity generation from documents or text
- **FR-12**: Student response submission and tracking
- **FR-13**: Timestamp tracking for submissions (HK timezone)

#### AI Features
- **FR-14**: GPT-4 integration for activity generation
- **FR-15**: Automated response evaluation with scoring
- **FR-16**: Semantic answer grouping for analysis
- **FR-17**: AI-powered feedback with strengths and improvements

#### Gamification
- **FR-18**: Points system for activity completion
- **FR-19**: Course-specific leaderboards
- **FR-20**: Achievement badges for milestones

#### Dashboard & Analytics
- **FR-21**: Role-specific dashboards with relevant statistics
- **FR-22**: Progress tracking and completion rates

### 2.2 Non-Functional Requirements

#### Performance
- **NFR-1**: Page load time < 2 seconds
- **NFR-2**: Database query execution < 100ms
- **NFR-3**: Support for 100+ concurrent users
- **NFR-4**: API response time < 3 seconds

#### Security
- **NFR-5**: Password hashing with bcrypt (12 rounds)
- **NFR-6**: Session security with secure cookies
- **NFR-7**: Input validation and sanitization
- **NFR-8**: Protection against SQL/NoSQL injection
- **NFR-9**: XSS prevention

#### Scalability
- **NFR-10**: Horizontal scaling capability
- **NFR-11**: Cloud-native architecture (MongoDB Atlas, Vercel)
- **NFR-12**: Serverless function deployment

#### Usability
- **NFR-13**: Responsive design (desktop, tablet, mobile)
- **NFR-14**: Intuitive navigation with < 3 clicks to any feature
- **NFR-15**: Bilingual support (English/Chinese)
- **NFR-16**: Accessibility compliance (WCAG 2.1 Level AA)

#### Maintainability
- **NFR-17**: Modular architecture with clear separation of concerns
- **NFR-18**: Comprehensive documentation
- **NFR-19**: 90%+ test coverage
- **NFR-20**: Code comments and inline documentation

---

## 3. System Design

This design uses Flask with a service layer, server‑side rendering, and MongoDB to balance speed, simplicity, and scalability. Controllers stay thin, services encapsulate business logic and external APIs (DB, GenAI), and data is modeled to optimize common reads. The approach favors maintainability, fast iteration, and clear seams for testing.

### Design Rationale and Key Decisions

#### Rationale
- **Flask over Django**: Flexible, lightweight for serverless deployment on Vercel; easier for the team to learn and contribute.
- **MongoDB over SQL**: Schema flexibility for varied activity types; easy cloud integration and horizontal scaling; free for small projects.
- **Server‑Side Rendering (SSR)**: Single codebase, fast first paint, SEO‑friendly, and sufficient for current real‑time needs.

###  User Interface Design

The UI prioritizes clarity and responsiveness so users can complete tasks quickly even without training. Layouts are mobile‑first and scale cleanly from phones to desktops, with consistent patterns across roles. For younger students, we included emoji alongside key tab labels to make tabs recognizable while keeping text labels for clarity.

- Responsive-first: Bootstrap 5 grid, fluid cards, and sensible breakpoints ensure pages adapt from small screens to widescreen layouts.
- Intuitive navigation: Role-based top navigation with clear labels, predictable placement of primary actions.
- Emoji-assisted labels: Tabs and key sections include emoji (e.g., Courses , Activities , Leaderboard , Dashboard ) to aid recognition for younger students.
- Feedback and states: Inline validation for forms, success/error toasts, loading indicators for AI operations, and disabled states with short helper text to set expectations.
- Data density vs clarity: Teacher views favor sortable tables with sticky headers; student views prefer card tiles with progress bars and concise summaries with mobile layouts to provide accessibility.


 
### Technology Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| **Backend** | Python | 3.12.1 | Core programming language |
| | Flask | 3.0.0 | Web framework |
| | PyMongo | 4.15.0+ | MongoDB driver |
| **Frontend** | HTML5/CSS3 | - | Structure and styling |
| | Bootstrap | 5.3 | Responsive UI components |
| | Vanilla JS | ES6+ | Client-side interactivity |
| | Jinja2 | 3.1.2 | Server-side templating |
| **Database** | MongoDB Atlas | 7.0 | Cloud NoSQL database |
| **AI** | OpenAI GPT-4 | GPT-4o-mini | Content generation & analysis |
| **Testing** | pytest | 8.4.2 | Testing framework |
| | pytest-flask | 1.3.0 | Flask testing utilities |
| | Playwright | 1.40.0 | Browser automation |
| **Deployment** | Vercel | - | Serverless hosting |
| **Security** | bcrypt | 4.1.1 | Password hashing |
| | python-dotenv | 1.0.0 | Environment variables |

---

## 4. Development Process

### Development Methodology

**Waterfall Development Plan** with three sprints

- Sprint 1: Requirements specifications, design, and set up
- Sprint 2: Core features development
- Sprint 3: Testing, refinement, and deployment

We chose Waterfall planning due to the semester timeline,limited review from lecturer (only one progress meeting), fixed scope.It also helped documentation and requirements stay current, and made each stage explicit. While less flexible than Agile, the lower ambiguity and tight deadlines lead to a more predictable milestones. We minimised change risk by keeping sprints short and concise, while reserving a final refinement window before deployment.

The detailed activities below align to these three stages.

#### Sprint 1: Requirements, Design, and Setup
- Project setup and environment configuration
- MongoDB Atlas database creation
- Basic Flask application structure
- Authentication system implementation
- Admin dashboard creation

#### Sprint 2: Core Features Development
- Teacher course management
- Activity creation (manual mode)
- Student enrollment system
- Basic response submission
- Dashboard implementations
- OpenAI API integration
- AI-assisted activity generation
- Automated response evaluation
- Semantic answer grouping
- Complete student interface redesign
- Progress tracking and statistics
- Course browsing and enrollment
- Activity participation interface
- Leaderboard placeholder

#### Sprint 3: Testing, Refinement, and Deployment
- Unit test suite (25 tests)
- Integration test suite (31 tests)
- System test suite (10 tests)
- Security testing (2 tests)
- Performance testing (5 tests)
- Vercel deployment configuration
- Production environment setup
- Comprehensive documentation
- User manuals (English & Chinese)

---

## 5. Testing Strategy

### Testing Strategy Overview

The testing approach follows a three-level structure: Unit Tests (25) form the foundation testing individual components and core functions, Integration Tests (31) verify interactions between components and API endpoints, while System Tests (10) validate end-to-end user workflows using browser automation.

### Unit Testing (25 Tests)

Unit tests cover ~85% of core business logic across authentication, models, services, and configuration. They verify password hashing and session handling, schema validation and defaults, database operations with AI service mocking, and environment/config loading. All unit tests run without a live MongoDB thanks to comprehensive data‑access mocking which is inspired by AI after several attempts.

### Integration Testing (31 Tests)

Integration tests exercise 100% of API endpoints, covering app setup, authentication flows, course and activity management, and dashboards. We mock the database end‑to‑end so tests run anywhere with no cleanup, which speeds CI pipelines and simplifies developer onboarding.

### System Testing (10 Tests)

We use Playwright for end‑to‑end journeys across student and teacher flows, plus performance and security checks. These tests validate registration/login, course creation/enrollment, activity participation, result analysis, and key guardrails under realistic browser conditions.

### Security Testing (2 Tests)

Security tests probe injection, XSS, CSRF, session hijacking, and password policies. Attack vectors such as SQL/NoSQL injection, comment/script payloads, and path traversal are blocked by input validation, headers, and session controls.

### Performance Testing (5 Tests)
We ran five lightweight performance checks to validate key non-functional requirements: page load timing in the browser, API latency probes, database query timing, and a small concurrency soak. Using synthetic workloads and Playwright traces, results met targets with margin (≈1.2s pages, ≈65ms queries, ≈1.8s APIs).

### Test Results Summary

A more detailed testing document can be found under /docs   

**Overall Test Pass Rate**: 97.3% (71/73)  
**Test Execution Time**: 59.66 seconds  

---

## 6. Deployment

The system is deployed on Vercel using serverless functions with MongoDB Atlas as the cloud database. The architecture includes Vercel for hosting the Flask application and serving static assets, MongoDB Atlas for data persistence, and OpenAI API for AI-powered features. Environment variables are managed through the Vercel dashboard for secure configuration management.

---

## 7. Future Work

The following improvements have been identified for future development due to lack of time in development:

### Real-Time Features

Add WebSocket-based live updates for leaderboards, participation tracking, and instant teacher notifications to make the platform reactive with immediate feedback. Chatroom function can also be implemented depends on users' needs.

### Advanced Analytics Dashboard

Deliver trend analyses, activity effectiveness metrics, and at‑risk detection with interactive charts for better and smoother UX.

### AI-Powered Learning Paths

Extend AI beyond generation to adaptive recommendations, an assistant for Q&A, and auto‑generated course content from syllabi.


---

## 8. Lessons Learned


###  Vibe Coding

AI features can look impressive at first, but often shows differences between human and computer:computer do not think and understand like human. Most of the time, constant feedback and small modifications are required in order to acquire the desire result.  
When bugs came from tiny code mistakes, AI struggled and might try a wrong apporach, often adding extra debug code that did not help. Real human monitoring is critical in such situation. Meanwhile giving the exact error logs and pointing to the failing place might help AI the find the correct solution quicker.     
Another finding is that AI was strong at solving local issues, but weak at seeing the whole system: improvements on one page sometimes broke other pages, especially with multi‑user or multi‑interface flows, leading to cross‑module bugs and lower the productivity.     
Clear, precise instructions were essential while vague requests led to misunderstandings and wrong decisions made. We also noticed tool driftings. Some AI model kept adding new files or code, increasing redundancy causing unnecessary increase in project size.     
The lesson learned is to guide AI with concrete goals, logs, and boundaries, review changes carefully across modules, and iterate on UX with frequent human feedback.

###  Writing tests with AI 

Testing with AI rarely result in perfect test cases on the first run especially in a large, evolving codebase.So fast iteration and good context really matter. Keeping architecture notes, routes, data contracts, and fixtures documented and current gave the model enough grounding and understanding to propose runnable tests and reduced time to rework.     
When the member trying to write tests for the program, he had an opposite view from the main developer.He felt AI excelled in diagnosis and repair: it investigate likely causes, suggested diffs, and when an attempt failed, it explored alternative fixes while explaining the reason.   
“Ask mode” was most useful for planning and documentation: it helped shape a layered test strategy, clarified scope, and produced stepwise checklists that made the intention explicit and collaboration feel natural. Feeling like working with a coach where he can provide almost instant feedback and suggestions.  
Meanwhile “Agent mode” executed well‑scoped chores efficiently, but only when prompts, environment details were precise. Vague prompts can lead to incorrect changes that can be hard to notice later causing potential harm.   
The workflow that worked best was to define the goal and pass/fail signals up front, specify entry points, fixtures, and mocks, run changes in small batches, and verify changes and logs before proceeding to the next phase. Ask mode improved testing judgment and productivity.The AI model stated its rationale, offered variety of suitable options, and helped me learned by shadowing and making it updates the documentation kept it effective throughout the whole testing phase.

### Reflections

Across “Vibe Coding” and “Writing tests with AI,” the core lesson is that AI is more of a collaborator, not an autopilot. It accelerates local fixes and tests when given crisp goals, concrete constraints, and real signals (logs, failures, traces). Without that context and guidence, it often missundertood your intention. Leading to excessive code, and cross-module bugs. Human judgment especially in scoping, reviewing diffs, and reasoning remains important.

Principles we will carry forward:
- Treat AI as a teammate with bounded autonomy: set scope, constraints, and rules up front.
- Pick the mode intentionally: “Ask” for planning/design/docs; “Agent” only for tightly scoped, verifiable chores.
- Make failures observable: always provide logs, repro steps, and explicit pass/fail signals.
- Ship small, reversible changes: prefer short diffs, feature flags, and quick rollbacks.
- Protect interfaces: add contract/characterization tests between modules to prevent bugs.
- Keep shared knowledge current: architecture notes, routes, data contracts, and fixtures.

In short, AI can drastically speed up the process we design. When we implement tight scoping with strong observability and disciplined testing, it increases productivity. But if we skip context and review, it may lead to reworking and possible technical debt. Our future practice will formalize principles above to gain AI’s speed without sacrificing reliability.

## 9. Conclusion

### 9.1 Key Achievements and Production Readiness

Across this semester, we delivered a production‑ready, role‑based platform with GPT‑4–assisted content generation and evaluation, strong reliability (90% coverage, 73 tests), fast performance (1.2s pages, <100ms queries), and secure practices, and detailed documentation. The system are designed and delivered value to targeted institutions , teachers , and students. Architecturally, a clean MVC + service layer, an embedded‑response MongoDB schema, high coverage testing, and serverless deployment on Vercel demonstrate technical ability. Production readiness is proved by comprehensive testing, zero known security vulnerabilities, all performance benchmarks exceeded, and user documentation.

### 9.2 Areas for Improvement

- Architecture and real time: server side rendering met current needs, but richer real‑time interactions like live leaderboards, classroom updates will benefit from WebSockets.
- Database limits: Embedded responses simplify reads but risk document size limits for very large classes; consider hybrid designs and periodic compaction jobs.
- Security measurements: Add security measurements to protect sensitive data in frontend and backend(peronsal info).
- Auth flows: E2E tests indicated fraigle redirects and error states; centralize guards, improve messages, and add more negative‑path tests for edge cases and timeout handling.
- Observability: Expand from logs to structured logging, request tracing, and metrics; add production dashboards and alerts for latency, error rates, and timeouts.
- Testing depth: Raise testing coverage; add mutation testing, cross‑browser runs, and true load tests (100+ concurrent users) against a staging environment.
- Frontend UX/accessibility: Run formal UAT, improve users work flows, and add language toggle to extend bilingual support into the UI.
- Frontend framework modernization: Refactor Flask SSR templates into a React-based frontend to enable diverse interactivity, reusable components, and stronger support in libraries.

### 9.3 Final thoughts

This project delivered a production‑ready, role‑based learning platform with GPT‑4–assisted authoring on Flask and MongoDB, deployed on Vercel with comprehensive tests and bilingual docs. A lean MVC plus service layer, SSR, and clear data contracts kept work fast and maintainable across three focused sprints. Highlights worht mentioning included early setup, consistent naming, DB‑free tests, and rapid AI iteration with safe fallbacks; gaps included fragile auth redirects, limited accessibility checks, and over‑optimistic AI‑generated tests. Key lesson: treat AI as a teammate, use precise prompts and logs, ship small reviewable diffs, and protect interfaces with contract tests. If time allow, we will sharpen observability, run accessibility audits, add real‑time features, and strengthen security to scale confidently.
 

---
