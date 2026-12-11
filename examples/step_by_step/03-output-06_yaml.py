"""Parse a real model's inventory summary through the YAML output contract."""

import argparse
import json
import os

from dotenv import find_dotenv, load_dotenv

from agently import Agently


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", action="store_true", help="Use direct ModelRequest instead of AgentExecution.")
    args = parser.parse_args()
    load_dotenv(find_dotenv(usecwd=True))
    Agently.set_settings("OpenAICompatible", {
        "base_url": os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        "api_key": os.environ["DEEPSEEK_API_KEY"],
        "model": os.getenv("DEEPSEEK_DEFAULT_MODEL", "deepseek-v4-flash"),
        "request_options": {"thinking": {"type": "disabled"}, "temperature": 0},
    })
    producer = Agently.create_request() if args.request else Agently.create_agent()
    result = (
        producer
        .input("Summarize this inventory and calculate the total number of units.")
        .info({"inventory": [{"name": "notebook", "units": 12}, {"name": "pen", "units": 7}]})
        .output({"summary": str, "total_units": int, "items": [{"name": str, "units": int}]}, format="yaml_literal")
        .get_data(max_retries=0)
    )
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()

# The model reads the supplied stock facts and generates one YAML document.
# Agently extracts the YAML boundary and materializes the typed dictionary.
# Default: AgentExecution bridges the stream; --request uses ModelRequest directly.
# Field completion events reconcile to typed values; stream consumption preserves lists.

# Expected key output (observed with DeepSeek deepseek-v4-flash):
# total_units: 19; items: notebook / 12, pen / 7.
# Literal YAML strings may retain a trailing newline; summary wording varies.
