<!--
Sync Impact Report:
Version change: N/A -> 1.0.0
Added sections: All principles and sections based on project requirements
Removed sections: None
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: RATIFICATION_DATE needs to be set when constitution is officially ratified
-->
# Physical AI & Humanoid Robotics -- Essentials Constitution

## Core Principles

### Simplicity
All implementations must prioritize simplicity and minimalism; Complex solutions require explicit justification and approval; Start with the simplest viable approach and only add complexity when absolutely necessary

### Accuracy
All content and code must be technically accurate and factually correct; Claims must be verifiable from authoritative sources; Accuracy takes precedence over completeness

### Minimalism
Minimal resource usage in all implementations; No heavy GPU usage or excessive embeddings; Prefer lightweight solutions that meet free-tier hosting constraints

### Fast Builds
All build processes must complete efficiently; Optimization for fast iteration cycles; Deployment processes should be quick and reliable

### Free-tier Architecture
All architecture decisions must support free-tier hosting; Solutions must be cost-effective and sustainable; No dependencies on paid services for core functionality

### RAG Answers Only from Book Text
The RAG chatbot must only provide answers based on book content; No external knowledge sources allowed; Maintains accuracy and consistency with published material

## Key Features and Constraints
Docusaurus textbook with RAG chatbot (Qdrant + Neon + FastAPI), Select Text → Ask AI functionality, Optional Urdu support and personalization, No heavy GPU usage, Minimal embeddings

## Development Workflow
Docusaurus-based textbook development, RAG system integration, GitHub Pages deployment, Clean UI implementation, Free-tier hosting compliance

## Governance
All implementations must comply with these principles; Changes to core architecture require justification against principles; Code reviews must verify adherence to constraints; Testing ensures accuracy and functionality

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE): Initial adoption date unknown | **Last Amended**: 2025-12-06