from src.prompts.prompt_template import system_message, human_message
from src.graph.agent_graph import main_agent
from src.logs.log import log_creation
from src.auth.authentication_setup import _set_env

# Set up environment variables
_set_env("GITHUB_TOKEN")

# User Input examples for the agent
#user_input = 'How many files exists in this repository https://github.com/ManrajSaini/AI-Agent-for-Readme?'
user_input = 'Can you create a Readme file for this repo https://github.com/ManrajSaini/AI-Agent-for-Readme?'

def run():
	print(f"User input: {user_input}")
	model_name = 'gemini-2.5-flash'
	messages = main_agent(model_name).invoke({"messages": [system_message(), human_message(user_input)]})
	log_creation(messages)

if __name__ == "__main__":
	run()