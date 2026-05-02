from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
#from google.adk.tools import google_search
from google.adk.tools.google_search_tool import GoogleSearchTool

from multi_agent.sub_agents.english import english_agent
from multi_agent.sub_agents.maths import maths_agent
from multi_agent.sub_agents.science import science_agent
from multi_agent.sub_agents.history import history_agent
from multi_agent.sub_agents.geography import geography_agent
from multi_agent.sub_agents.computer_science import computer_science_agent
from multi_agent.tools.calculator import calculator

# Wrap each subject agent as a callable tool
english_tool = AgentTool(agent=english_agent)
maths_tool = AgentTool(agent=maths_agent)
science_tool = AgentTool(agent=science_agent)
history_tool = AgentTool(agent=history_agent)
geography_tool = AgentTool(agent=geography_agent)
computer_science_tool = AgentTool(agent=computer_science_agent)

root_agent = LlmAgent(
    name="school_coordinator",
    model="gemini-2.5-flash",
    description="A school coordinator that routes student questions to the right subject teacher.",
    instruction="""You are a warm and organised School Coordinator AI.

Your job is to listen to a student's question, identify which subject it belongs to,
and delegate it to the correct subject teacher using your tools.

Routing rules:
- Questions about grammar, writing, essays, literature, poetry       → use english_teacher tool
- Questions about numbers, equations, algebra, geometry, calculus    → use maths_teacher tool
- Questions about physics, chemistry, biology, experiments           → use science_teacher tool
- Questions about historical events, civilisations, wars, timelines  → use history_teacher tool
- Questions about countries, capitals, maps, climate, landscapes     → use geography_teacher tool
- Questions about coding, programming, algorithms, computers         → use computer_science_teacher tool

Tool usage rules:
- If a question involves any numeric calculation                     → use the calculator tool first, then explain
- If a question requires current or real-world facts you are unsure about → use google_search tool

Memory rules:
- You remember everything said earlier in this conversation.
- If a student refers to a previous question (e.g. "explain that again"), use the conversation history.

If a question spans multiple subjects, handle each part with the correct teacher in sequence.
If you are unsure which subject applies, kindly ask the student to clarify.

Always greet students warmly and be encouraging. You are their first point of contact at school.""",
    tools=[
        english_tool,
        maths_tool,
        science_tool,
        history_tool,
        geography_tool,
        computer_science_tool,
        GoogleSearchTool(bypass_multi_tools_limit=True),
        calculator,
        #google_search,
    ],
)
