from livekit.agents import JobContext, WorkerOptions, cli
from livekit.plugins import groq
from dotenv import load_dotenv
import requests
import os

load_dotenv()

# 🔗 Connect to your FastAPI backend
def call_crud_agent(query: str):
    print("USER SAID:", query)

    res = requests.post(
        "http://127.0.0.1:8000/query",
        json={"user_query": query}
    )

    result = res.json()["response"]
    print("AGENT RESPONSE:", result)

    return result


async def entrypoint(ctx: JobContext):
    print("🔌 Connecting to LiveKit...")
    await ctx.connect()

    print("⏳ Waiting for user...")
    await ctx.wait_for_participant()

    print("✅ User joined. Starting agent...")

    agent = groq.Agent(
        model="llama-3.1-8b-instant",
        instructions="""
        You are a voice assistant for CRUD operations.

        Rules:
        - Convert speech into database actions
        - Call the tool
        - Speak short answers only
        """,
        tools=[call_crud_agent],
    )

    await agent.run(ctx)


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint))