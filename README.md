# Data Harmonization Agent

An intelligent agent built with the [Google Agent Development Kit (ADK)](https://adk.dev/) that automates the mapping and transformation of data between disparate CSV schemas.

## Overview

The Data Harmonization Agent analyzes source and destination CSV samples to provide:
1.  **Semantic Mapping:** Automatically identifying matching columns across schemas.
2.  **Transformation Logic:** Suggesting steps for data cleanup (renaming, splitting, formatting).
3.  **Executable Code:** Generating production-ready Python/Pandas snippets to perform the harmonization.

## Prerequisites

-   Python 3.11+
-   [uv](https://docs.astral.sh/uv/) (recommended for dependency management)
-   Google Cloud Project with Vertex AI API enabled

## Usage

### Run the Sample Test Script
A pre-configured test script is available for a quick smoke test:
```bash
uv run python test_agent.py
```

## Example

Check out the `examples/` directory for detailed walkthroughs.

-   **User Profile Harmonization:** [examples/user_profile_harmonization.md](examples/user_profile_harmonization.md) - Shows how to split `full_name` into `first_name` and `last_name` while renaming IDs and dates.

## Configuration

The agent is configured to use:
-   **Model:** `gemini-flash-latest`
-   **Project:** `YOUR_PROJECT_ID` (Configured in `app/agent.py`)

## Development

-   **Agent Logic:** `app/agent.py`
