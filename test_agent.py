import asyncio
from app.agent import root_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

async def main():
    session_service = InMemorySessionService()
    user_id = "test_user"
    session_id = "test_session"
    app_name = "harmonization_app"
    
    await session_service.create_session(app_name=app_name, user_id=user_id, session_id=session_id)
    runner = Runner(agent=root_agent, app_name=app_name, session_service=session_service)

    print("Sending prompt to agent...")
    prompt = """Source CSV:
id,full_name,joined_on
1,John Doe,2023-01-01

Destination CSV:
user_id,first_name,last_name,signup_date"""

    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=types.Content(role="user", parts=[types.Part.from_text(text=prompt)]),
    ):
        if event.is_final_response():
            print("\nAgent Response:")
            print(event.content.parts[0].text)

if __name__ == "__main__":
    asyncio.run(main())
