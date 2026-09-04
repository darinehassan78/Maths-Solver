"""Assessments & Revision — a new, isolated feature module.

Completely separate from the two existing named agents (Logic-Solve in
app/api/routes/solve.py + app/agents/, Newton-Notes in
app/api/routes/notes.py + app/content/ + app/schemas/notes.py). Neither of
those is imported or modified by anything in this package.

This module DOES read app/core/curriculum_data.py (the shared
Curriculum enum / TOPICS taxonomy) as a reference point so curriculum
labels used here line up with the rest of the app, and it treats
Newton-Notes' own content files as a read-only cross-check when authoring
question-bank content — but the question bank, schema, generators,
marking engine and validation all live here, independently.
"""
