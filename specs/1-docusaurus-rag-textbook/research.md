# Research: Docusaurus RAG Textbook Implementation

## Phase 0 Research Summary

This document captures the research and technology decisions made for implementing the Docusaurus RAG Textbook feature based on the provided implementation phases.

## Decision: Content Creation Strategy
**Rationale**: For Phase 1, textbook content needs to be structured for optimal retrieval while maintaining conciseness. The content will be organized in Docusaurus markdown format with clear headings and sections to enable effective chunking for the RAG system.

**Alternatives considered**:
- Unstructured text vs. well-structured markdown with semantic headings
- Large chapters vs. smaller, focused sections for better retrieval

## Decision: Frontend Framework - Docusaurus
**Rationale**: Docusaurus is chosen as specified in user requirements. It provides excellent documentation site capabilities, built-in search, and is optimized for content-heavy sites like textbooks. It supports custom plugins for the select-text query bridge.

**Alternatives considered**:
- Gatsby (more complex, larger bundle)
- Next.js (requires more custom setup for documentation features)
- VuePress (less mature ecosystem)

## Decision: Frontend Theme and UI
**Rationale**: A clean, minimal theme will be implemented focusing on readability and fast loading times to meet the non-functional requirements. The theme will include proper typography for educational content and responsive design.

**Alternatives considered**:
- Feature-heavy themes vs. minimal approach (chose minimal to align with constitution principle of simplicity)

## Decision: Select-Text Query Bridge Implementation
**Rationale**: A custom Docusaurus plugin will be created to capture text selection and trigger the RAG interface. This provides a seamless user experience for the select-text-to-question feature.

**Alternatives considered**:
- Browser extension vs. integrated solution (chose integrated to reduce complexity)

## Decision: Backend Framework - FastAPI
**Rationale**: FastAPI is selected as specified in user requirements. It provides excellent performance, automatic API documentation, and strong typing. It's lightweight and suitable for free-tier deployment.

**Alternatives considered**:
- Flask (slower, less modern)
- Django (too heavy for this use case)

## Decision: Vector Database - Qdrant
**Rationale**: Qdrant is chosen as specified in user requirements. It offers efficient vector storage and similarity search capabilities needed for the RAG system. It supports various embedding models and provides good performance for the expected scale.

**Alternatives considered**:
- Pinecone (paid service, not free-tier compatible)
- Weaviate (more complex setup)
- FAISS (requires more custom infrastructure)

## Decision: Metadata Storage - Neon Postgres
**Rationale**: Neon is selected as specified in user requirements. It provides a serverless PostgreSQL solution that's free-tier compatible and suitable for storing interaction logs and metadata as required by the functional requirements.

**Alternatives considered**:
- SQLite (less scalable, fewer collaboration features)
- MongoDB (different architecture than needed)

## Decision: Textbook Content Processing Pipeline
**Rationale**: The content will be chunked using semantic boundaries (paragraphs, sections) rather than fixed token counts to preserve context. Embeddings will be generated using a lightweight model suitable for free-tier usage to meet the "no GPU dependency" requirement.

**Alternatives considered**:
- Fixed-size chunks vs. semantic chunks (chose semantic for better retrieval quality)
- Heavy embedding models vs. lightweight models (chose lightweight for free-tier compliance)

## Decision: RAG Implementation Strategy
**Rationale**: The RAG system will implement strict content boundaries to ensure responses only come from textbook content, preventing hallucinations. Context-limited answering will be implemented with proper source attribution.

**Alternatives considered**:
- Open-ended responses vs. content-bound responses (chose content-bound to align with constitution principle)

## Decision: Deployment Strategy
**Rationale**: Frontend on GitHub Pages (free, reliable) and backend on free-tier cloud providers (e.g., Railway, Render, or similar) to meet the free-tier requirement while ensuring availability.

**Alternatives considered**:
- All-in-one deployment vs. split deployment (chose split for better scalability and maintenance)