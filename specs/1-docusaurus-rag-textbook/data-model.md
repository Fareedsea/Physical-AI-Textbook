# Data Model: Docusaurus RAG Textbook

## Entities

### Textbook Content
- **ID**: Unique identifier for the textbook
- **Title**: Title of the textbook (Physical AI & Humanoid Robotics)
- **Version**: Version number of the textbook content
- **Chapters**: Array of chapter objects
  - **Chapter ID**: Unique identifier for the chapter
  - **Title**: Chapter title
  - **Content**: Text content of the chapter
  - **Sections**: Array of section objects
    - **Section ID**: Unique identifier for the section
    - **Title**: Section title
    - **Content**: Text content of the section
    - **Embeddings**: Vector representation of the content
- **CreatedAt**: Timestamp when content was created
- **UpdatedAt**: Timestamp when content was last updated

### User Query
- **ID**: Unique identifier for the query
- **Content**: The actual question text from the user
- **Context**: Additional context (selected text, chapter/section reference)
- **UserID**: Identifier for the user (anonymous for now)
- **Timestamp**: When the query was submitted
- **Source**: How the query was submitted (direct input, text selection)

### AI Response
- **ID**: Unique identifier for the response
- **QueryID**: Reference to the associated query
- **Content**: The AI-generated response text
- **Sources**: Array of content IDs that informed the response
- **Confidence**: Confidence score for the response
- **Timestamp**: When the response was generated
- **TokensUsed**: Number of tokens in the response

### Interaction Log
- **ID**: Unique identifier for the log entry
- **UserID**: Identifier for the user (anonymous for now)
- **QueryID**: Reference to the associated query
- **ResponseID**: Reference to the associated response
- **Timestamp**: When the interaction occurred
- **Duration**: Time taken to process the query
- **Feedback**: Optional user feedback (positive/negative)

## Relationships

- Textbook Content contains multiple Chapters
- Chapters contain multiple Sections
- User Queries reference specific Content sections for context
- AI Responses are linked to specific User Queries
- Interaction Logs track Query-Response pairs

## Validation Rules

- Textbook Content must have a valid title and at least one chapter
- Chapters must have unique titles within the textbook
- Sections must have unique titles within a chapter
- User Queries must not exceed maximum length (to prevent abuse)
- AI Responses must be linked to a valid query
- Interaction Logs must have valid timestamps