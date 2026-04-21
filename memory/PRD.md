# BVG Germany — Product Requirements Document

## Original Problem Statement
Premium, corporate, modern, high-trust website for **BVG Germany**, an international workforce recruitment and deployment initiative by BVG India Limited. Connects skilled Indian workforce (nursing, housekeeping, MEP) with German employers. Led by Sachin Gundre (Germany Lead), under CEO Rupal Sinha and VP Ajay Kumar Raina. Palette: Dark blue (#0A1F44), white, light grey. Tone: Siemens/SAP-level institutional trust.

## User Personas
1. **German Employers** — hospitals, care homes, facility operators, industrial companies. Formal, precise tone.
2. **Indian Candidates** — nurses, MEP technicians, housekeeping. Aspirational, opportunity-driven tone.

## Core Requirements (Static)
- Cinematic hero with India↔Germany narrative
- About BVG Germany with leadership (Germany Lead + CEO + VP)
- 3 Service cards (Recruitment, Training, Deployment)
- 6-step Process Flow visualization
- For Employers (dark-blue block, dual CTAs)
- For Candidates (light block, Apply CTA)
- Platform / Technology showcase (dashboard)
- Contact section with Employer + Candidate forms (Tabs)
- EN/DE language toggle throughout
- Footer with India HQ + Germany office

## Implemented (2025-12)
- **Backend (FastAPI + MongoDB)**
  - `GET /api/` health
  - `POST /api/enquiries/employer` + `GET /api/enquiries/employer`
  - `POST /api/applications/candidate` + `GET /api/applications/candidate`
  - `GET /api/stats`
  - Pydantic validation with `EmailStr`; ISO-serialized timestamps; `_id` excluded from responses
- **Frontend (React + Tailwind + shadcn UI + Framer Motion)**
  - Fonts: Outfit (heading) + IBM Plex Sans (body)
  - Swiss/Siemens-inspired grid layout with 1px borders, sharp corners (`rounded-none`)
  - Sticky glassmorphism header with EN/DE toggle, mobile menu
  - Hero with KPIs and India↔Germany map visual
  - Leadership trio card (CEO, VP, Germany Lead inverted dark card)
  - Services (3 cards with line icons, numbered)
  - 6-step Process Flow (horizontal on desktop, vertical on mobile)
  - Employers section on dark blue background with dual CTAs
  - Candidates section with photo collage + Apply CTA
  - Platform section with dashboard image + 4 feature bento
  - Contact: Tabs switching Employer vs Candidate forms; success toasts (sonner); India + Germany contact cards
  - Footer (dark blue) with nav + addresses
  - Full EN ↔ DE translation dictionary, persisted in `localStorage`
  - `data-testid` on every interactive element
- **Testing**: 100% pass on backend (10 pytest cases) and frontend E2E (testing_agent_v3).

## Backlog / Next
### P1
- Admin dashboard to view Employer enquiries + Candidate applications (auth required)
- Email notifications on new submission (Resend / SendGrid integration)
- Rate limiting / captcha on public POST endpoints
- SEO: meta tags, Open Graph, structured data (Organization schema)

### P2
- Blog / Insights section for thought leadership
- Case studies / success stories (post-deployment testimonials)
- Expanded German translation review by native speaker
- Replace stock imagery with on-location BVG photography
- Analytics (GA4 / Plausible) and conversion tracking

### P3
- Employer self-service portal (RFP tracking, candidate shortlists)
- Candidate application status tracking
- Integration with ATS / HRIS for employer partners
