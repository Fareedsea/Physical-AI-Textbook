---
id: 1
title: create-project-constitution
stage: constitution
date: 2025-12-06
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: main
user: user
command: /sp.constitution "Physical AI & Humanoid Robotics -- Essentials" project setup
labels: [constitution, project-setup, documentation]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
## Project Name

**Physical AI & Humanoid Robotics -- Essentials**

## Purpose

To design and publish a short, clean, professional, AI-native textbook
based on the Physical AI & Humanoid Robotics course using a modern
Docusaurus UI and a fully integrated free-tier RAG chatbot.

## Scope of Book

1.  Introduction to Physical AI\
2.  Foundations of Robotics: Systems, Structure & Core Mechanisms\
3.  Human-Inspired Design Principles in Humanoid Robotics\
4.  Perception Systems in Humanoids\
5.  AI, Deep Learning & Control Systems\
6.  Humanoid Locomotion and Manipulation

## Core Principles

-   Simplicity\
-   Accuracy\
-   Minimalism\
-   Fast builds\
-   Free-tier architecture\
-   RAG answers ONLY from book text

## Key Features

-   Docusaurus textbook\
-   RAG chatbot (Qdrant + Neon + FastAPI)\
-   Select Text → Ask AI\
-   Optional Urdu & personalization

## Constraints

-   No heavy GPU usage\
-   Minimal embeddings

## Success Criteria

-   Smooth GitHub Pages deployment\
-   Accurate chatbot\
-   Clean UI\
-   Free-tier hosting success
```

## Response snapshot

I've successfully updated the project constitution at `.specify/memory/constitution.md` with your project-specific values. Here's the summary:

**New Version**: 1.0.0 (initial version)
**Bump Rationale**: Initial creation of the constitution based on your project requirements

**Key Changes Made**:
- Replaced all placeholder tokens with actual project values
- Added six core principles: Simplicity, Accuracy, Minimalism, Fast Builds, Free-tier Architecture, and RAG Answers Only from Book Text
- Included project constraints and development workflow
- Added governance rules specific to your project
- Created a sync impact report at the top of the file

**Files Updated**:
- `.specify/memory/constitution.md`

**Suggested Commit Message**: `docs: create constitution v1.0.0 for Physical AI & Humanoid Robotics textbook`

**Follow-up Items**:
- The RATIFICATION_DATE is marked as a TODO and needs to be set when the constitution is officially ratified
- Templates in `.specify/templates/` may need updates to align with the new principles (marked as pending in the sync report)

The constitution now accurately reflects your project requirements for the Physical AI & Humanoid Robotics textbook with Docusaurus UI and RAG chatbot integration.

## Outcome

- ✅ Impact: Created initial project constitution with 6 core principles reflecting project requirements
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with project-specific values
- 🔁 Next prompts: Project constitution is established, can proceed with spec development
- 🧠 Reflection: Constitution properly captures the essence of the Physical AI textbook project with focus on simplicity, accuracy, and free-tier architecture

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS - Constitution properly created with all required elements
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed with feature specification based on established constitution