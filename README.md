# Personal Chef Agent

A LangGraph-powered AI agent that acts as your personal chef. It helps you find recipes based on the ingredients you have on hand, either through text or images.

## Project Overview

Welcome to your **Personal Chef Agent**! This AI-powered companion is designed to help you make the most of what's already in your kitchen. Whether you have a few loose vegetables or a mysterious assortment of leftovers, this agent takes the guesswork out of meal planning.

### Key Features:
- **Ingredient-Based Recipes**: Just list what you have (or upload a photo!), and the chef will find delicious recipes tailored to your available ingredients.
- **Smart Web Search**: It uses advanced search tools to find the best instructions and culinary inspiration from across the web.
- **Visual Recognition**: Can't be bothered to type? Simply show the chef an image of your ingredients, and it will handle the rest.
- **Step-by-Step Guidance**: Get full recipe instructions on demand to help you cook with confidence.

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
