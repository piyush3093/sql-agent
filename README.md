# SQL-Agent

This repository contains the code for a simple SQL Agent that runs using Gemini API. This agent can answer your questions to get the relevant queries from the [Chinook Database](https://github.com/lerocha/chinook-database/tree/master), run those queries and save the output to a csv file. The query won't run without a human sign off, this is built into the system and won't be bypassed by the conversation as it is prompted clearly within the instructions.

To test the model on your local PC, you will have to provide your google gemini API Key that can be generated on the Google AI Studio.

---

### Steps to run the agent on your PC:

1. Clone the repository
```
git clone https://github.com/piyush3093/sql-agent.git
```
2. Create an enviroment
```
conda create -n sql-agent python=3.13
conda activate sql-agent
```
3. Install the required libraries
```
pip install -r requirements.txt
```
4. Create a .env file with your API Key and Model ID that you want to use (gemini-3.6-flash recommended). Here's how the file should look like:
```
GEMINI_API_KEY="[your key here]"
MODEL_ID="gemini-3.6-flash"
```
5. Run the agent
```
python agent.py
```

---
Please find the database schema [here](./data/sqlite-sample-database-diagram.pdf)

Please see this sample conversation on how the Agent could be queried.

![sample conversation](./images/sample_conversation.png)