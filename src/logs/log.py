import json
import os
from datetime import datetime

def log_creation(messages: dict):
    """
    Create a log from a dictionary and save it to a file.
    
    :param messages: The dictionary to be logged.
    """

    # Get the current time for the log
    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Initialize token counters
    input_tokens_sum = 0
    output_tokens_sum = 0

    # Temp text to store the log
    temp_log = "\n" + "=" * 50 + "\n"

    for m in messages["messages"]:
        m.pretty_print()
        m_dict = m.dict()
        temp_log += json.dumps(m_dict, indent=2) + "\n"

        # Collect token usage across providers
        # OpenAI (LangChain): response_metadata.token_usage = {prompt_tokens, completion_tokens}
        # Gemini (LangChain Google): usage_metadata may include input_token_count/output_token_count
        # Fallback to multiple possible key names.
        rm = getattr(m, 'response_metadata', {}) or {}
        um = getattr(m, 'usage_metadata', {}) or {}

        def _get_int(d: dict, *keys) -> int:
            for k in keys:
                if isinstance(d.get(k), int):
                    return d.get(k)  # type: ignore[return-value]
            return 0

        input_tokens_sum += (
            _get_int(rm, 'prompt_tokens', 'input_tokens', 'input_token_count', 'inputTokenCount')
            or _get_int(um, 'prompt_tokens', 'input_tokens', 'input_token_count', 'inputTokenCount')
        )
        output_tokens_sum += (
            _get_int(rm, 'completion_tokens', 'output_tokens', 'output_token_count', 'outputTokenCount')
            or _get_int(um, 'completion_tokens', 'output_tokens', 'output_token_count', 'outputTokenCount')
        )

    print("\n" + "=" * 50 + "\n")
    print(f"Total input tokens: {input_tokens_sum}")
    print(f"Total output tokens: {output_tokens_sum}")
    print(f"Total tokens: {input_tokens_sum + output_tokens_sum}")

    # Create a log to be saved in a txt file
    log = "=" * 50 + "\n"
    log += f"Log created on: {current_time}\n"
    log += f"Total input tokens: {input_tokens_sum}\n"
    log += f"Total output tokens: {output_tokens_sum}\n"
    log += f"Total tokens: {input_tokens_sum + output_tokens_sum}\n"
    log += temp_log
    log += "End of log\n"
    log += "=" * 50 + "\n"

    # Save the log to a file
    log_dir = os.path.join(os.path.dirname(__file__))
    log_path = os.path.join(log_dir, f"agent_log_{current_time}.txt")
    with open(log_path, "w") as f:
        f.write(log)