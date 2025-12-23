# Personal Chef Agent

A LangGraph-powered AI agent that acts as your personal chef. It helps you find recipes based on the ingredients you have on hand, either through text or images.

## Project Overview

You are a personal chef. The user will give you a list of ingredients they have left over in their house or provide an image of the leftover ingredients.

Using the `search_recipe` tool, search the web for recipes that can be made with the ingredients they have.

Return recipe suggestions and eventually the recipe instructions to the user, if requested.

## Setup

### Prerequisites

- [uv](https://docs.astral.sh/uv/) installed on your machine.

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/mahesh-yadav/personal-chef-agent.git
   cd personal_chef_agent
   ```

2. Sync the environment and install dependencies using `uv`:
   ```bash
   uv sync
   ```

### Environment Configuration

Copy the `.env.example` file to `.env` and add your environment values:

```bash
cp .env.example .env
```

Make sure to provide values for the following keys in your `.env` file:
- `OPENAI_API_KEY`: Your OpenAI API key.
- `TAVILY_API_KEY`: Your Tavily API key for web search functionality.
- `LANGSMITH_API_KEY` (Optional): If you want to use LangSmith for tracing.

## How to Run

### 1. Using Jupyter Notebook
Run the agent interactively from the notebook:
- Open `notebooks/personal_chef.ipynb`.
- Follow the steps in the notebook to interact with the agent.

### 2. Local Debugging with LangGraph Studio
To run the agent for local debugging using LangGraph Studio, use the following command:

```bash
uv run langgraph dev
```

This will start the LangGraph development server. You can then use LangGraph Studio to visualize and debug the agent's graph.
