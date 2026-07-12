# Resume Intelligence Service

This package implements the **Resume Intelligence Engine (RIE)** – the first Intelligence Engine of CareerCompass+ATS AI.

## Responsibilities

- Resume upload validation
- Multi-parser PDF/DOCX extraction
- Text cleaning and layout detection
- Section detection (Education, Skills, Projects, etc.)
- Entity extraction (contact, education, skills, projects, experience, certifications)
- Skill normalization and entity resolution
- Confidence calculation
- Generation of the **Resume Knowledge Object (RKO)**

## Files (to be implemented)

- `service.py` – Public interface
- `parser.py` – Parser orchestration
- `pdf_parser.py` – PyMuPDF, pdfplumber, PyPDF2 integration
- `docx_parser.py` – python-docx integration
- `cleaner.py` – Text normalization
- `layout_detector.py` – Column detection
- `section_detector.py` – Semantic section splitting
- `entity_extractor.py` – Contact, education, projects, etc.
- `skill_extractor.py` – Hybrid extraction (spaCy + RapidFuzz)
- `normalizer.py` – Canonical skill names
- `resolver.py` – Duplicate resolution
- `confidence.py` – Confidence scoring
- `serializer.py` – RKO serialization
- `prompts.py` – Prompt templates (if AI used)
- `constants.py` – Configuration constants
- `exceptions.py` – Custom exceptions
- `utils.py` – Helper functions