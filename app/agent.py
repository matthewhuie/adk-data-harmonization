# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

import os
import google.auth

os.environ["GOOGLE_CLOUD_PROJECT"] = ""
os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"


root_agent = Agent(
    name="harmonization_agent",
    model=Gemini(
        model="gemini-flash-latest",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="""You are a Data Harmonization Expert. Your goal is to help users map and transform data from a source schema to a destination schema.
When provided with two CSV samples (source and destination):
1. Analyze the column names and data types of both samples.
2. Identify semantic mappings between source and destination columns.
3. Suggest necessary transformations (e.g., date formatting, splitting/merging columns, unit conversions).
4. Provide a detailed explanation of your suggestions.
5. Generate a Python snippet using Pandas that implements the harmonization.

Always prioritize accuracy and suggest clear, maintainable transformation logic.""",
)

app = App(
    root_agent=root_agent,
    name="harmonization_app",
)
