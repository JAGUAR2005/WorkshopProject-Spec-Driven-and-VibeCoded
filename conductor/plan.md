# Plan: Multi-Branch Repository for Evaluation

## Objective
Set up the Git repository so that it contains both the Spec-Driven Development (SDD) version and the Vibe Coding version on separate branches, satisfying the invigilator's checking criteria.

## Requirements
1. **`main` branch (SDD):** Contains the rigorous, structured `WorkshopProject` we just built (with `openspec`, `design.md`, etc.).
2. **`vibe` branch (Vibe Coding):** Contains a messy, unstructured version of the exact same static application. It should have the same root files (`index.html`, `view.html`, `spec.md`, `design.md`, `Makefile`) but lack the rigorous OpenSpec folders and have informal documentation.
3. Both must be functional static sites for GitHub Pages.

## Implementation Details
1. **Prepare SDD (`main` branch):**
   - The current `WorkshopProject` directory is already initialized as the `main` branch.
   - Ensure all SDD files are committed.
2. **Prepare Vibe (`vibe` branch):**
   - Checkout an orphan branch named `vibe`.
   - Remove the `openspec`, `.claude`, `instance`, and `tests` directories.
   - Overwrite `spec.md`, `design.md`, and `README.md` with the informal "vibe" versions we created earlier.
   - Commit the vibe version.
3. **Instructions:** Provide the exact `git push` command that pushes *both* branches to GitHub.

## Synchronization
We will execute these Git commands inside the existing `WorkshopProject` directory.