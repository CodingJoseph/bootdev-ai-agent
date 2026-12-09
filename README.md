# bootdev-ai-agent
*(Guided Project) Build an AI Agent in Python from Boot.dev*

This is considered a toy version of something like Claude Code. As such, use at your own risk as even those official tools are not fully secure.

If you would like to download and fiddle around with this, **you must create an account with openrouter.ai and get your API key there.**
Then, you copy-paste it in between the single-quotes for the **OPENROUTER_API_KEY** variable in the **.env file** in the root of the project folder.

## How to use
The general command to use to communicate with the AI-agent (in WSL 2.0) is:
uv run main.py "example question one would ask AI" --verbose
--verbose is an optional flag that can provide additional details for the AI agent's response like tokens used

Once setup, you can run some commands in Linux (or WSL 2.0) like:
uv run main.py "how does the calculator render results to the console?"
uv run main.py "use run_python_file to run tests.py" --verbose
uv run main.py "use get_files_info to list the files in the working directory" --verbose
