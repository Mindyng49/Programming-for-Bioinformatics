# SECB3203 Lab 7 - Object-oriented programming

Student: MINDY NG YU FANG, A24CS0267

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/models.py` : DNASequence, BiologicalSample and SampleCollection (my code)
- `src/sequence_utils.py` : given, complete (Week 5 module). Do not edit it.
- `tests/` : visible tests and my own tests (`test_lab07_models.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic. Write here one design decision you made and why.

Design Decision: Using Composition in BiologicalSample

I decided to use composition in the BiologicalSample class by storing a DNASequence object inside the sample instead of making BiologicalSample inherit from DNASequence. This is because a biological sample has a DNA sequence, but it is not itself a DNA sequence. This design makes the code easier to organise, maintain and reuse.
