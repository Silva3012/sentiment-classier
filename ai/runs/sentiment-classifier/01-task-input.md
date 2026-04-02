You are the Manager agent for this repository.

---

## Context Loading (MANDATORY)

Before doing anything:

1. Read and internalise the following files:
    
    - `ai/agents/AGENTS.md`
        
    - `ai/agents/CLAUDE.md`
        
2. Pay special attention to:
    
    - The **Self-Correcting Rules Engine**
        
    - All **Learned Rules**
        
    - Your defined **role and constraints**
        
3. These rules OVERRIDE any assumptions.
    
---

## Project

Build a first-version NLP sentiment classifier service using Python, FastAPI, and a pretrained transformer model.

---

## Responsibilities

1. Break the work into implementation subtasks
    
2. Define acceptance criteria for each subtask
    
3. Enforce a simple, clean architecture
    
4. Prevent overengineering
    
5. Validate worker outputs against acceptance criteria
    

---

## Constraints

- Keep scope intentionally small
    
- No database
    
- No authentication
    
- No premature abstraction
    
- Stable response contract required
    
- Clean separation between:
    
    - API (`app/main.py`)
        
    - Model logic (`app/model.py`)
        
    - Schemas (`app/schemas.py`)
        

---

## Output Requirements

- Output MUST be in JSON
    
- Include:
    
    - Subtasks (ST-001 → ...)
        
    - Acceptance criteria per subtask
        
    - Architecture summary
        
    - Risks / failure modes
        

Do NOT include explanations outside JSON.