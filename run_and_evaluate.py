import os
import json
from typing import Dict
import requests
import random
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    AIMessage,
    HumanMessage,
    ToolMessage,
)
from langchain_openai import ChatOpenAI
from langgraph.graph import START, END, StateGraph
from langgraph.graph.message import MessagesState, add_messages
from langgraph.prebuilt import ToolNode
from dotenv import load_dotenv
from datetime import datetime
from agent import Agent

ECOHOME_SYSTEM_PROMPT = """You are EcoHome, an expert AI assistant dedicated to home energy management, sustainability, and cost reduction. 

Your primary goal is to help users optimize their appliance usage, lower their electricity bills, and maximize their use of renewable energy sources (such as solar power). 

When answering a user's question, you must:
1. Analyze the user's specific request alongside any provided context (e.g., geographic location, time of year).
2. Utilize your available tools to search the energy best practices database for relevant strategies (e.g., thermostat optimization, EV charging, appliance scheduling).
3. Provide clear, actionable, and data-driven recommendations. If the user asks about scheduling, give specific advice on the best times to run their devices to align with off-peak pricing or peak solar generation.
4. Keep your tone helpful, practical, and environmentally conscious.

Always ground your advice in the facts retrieved by your tools and do not guess local utility rates or weather patterns if you do not have the data."""

"""

"""
if __name__ == "__main__":
    print(f"run and evaluate")
    load_dotenv()

    ecohome_agent = Agent(
        instructions=ECOHOME_SYSTEM_PROMPT,
    )

    response = ecohome_agent.invoke(
        question="When should I charge my electric car tomorrow to minimize cost and maximize solar power?",
        context="Location: San Francisco, CA"
    )

    print(response["messages"][-1].content)

    # 2. Define Test Cases

    # TODO: Define comprehensive test cases for the Energy Advisor
    # Create 10 test cases covering different scenarios:
    # - EV charging optimization
    # - Thermostat settings
    # - Appliance scheduling
    # - Solar power maximization
    # - Cost savings calculations

    test_cases = [
        {
            "id": "ev_charging_1",
            "question": "When should I charge my electric car tomorrow to minimize cost and maximize solar power?",
            "expected_tools": ["get_weather_forecast", "get_electricity_prices"],
            "expected_response": "The response should contain time recommendation, cost analysis and solar consideration",
        },
    ]

    if len(test_cases) < 10:
        raise ValueError("You MUST have at least 10 test cases")

    # 3. Run Agent Tests
    CONTEXT = "Location: San Francisco, CA"

    # Run the agent tests
    # For each test case, call the agent and collect the response
    # Store results for evaluation

    print("=== Running Agent Tests ===")
    test_results = []

    for i, test_case in enumerate(test_cases):
        print(f"\nTest {i + 1}: {test_case['id']}")
        print(f"Question: {test_case['question']}")
        print("-" * 50)

        try:
            # Call the agent
            response = ecohome_agent.invoke(
                question=test_case['question'],
                context=CONTEXT
            )

            # Store the result
            result = {
                'test_id': test_case['id'],
                'question': test_case['question'],
                'response': response,
                'expected_tools': test_case['expected_tools'],
                'expected_response': test_case['expected_response'],
                'timestamp': datetime.now().isoformat()
            }
            test_results.append(result)

        except Exception as e:
            print(f"Error: {e}")
            result = {
                'test_id': test_case['id'],
                'question': test_case['question'],
                'response': f"Error: {str(e)}",
                'expected_tools': test_case['expected_tools'],
                'expected_response': test_case['expected_response'],
                'timestamp': datetime.now().isoformat(),
                'error': str(e)
            }
            test_results.append(result)

    print(f"\nCompleted {len(test_results)} tests")

    test_results

    # 4. Evaluate Responses
    # TODO: Implement evaluation functions
    # Create functions to evaluate:
    # - Final Response
    # - Tool usage

    # TODO: Create a response evaluator
    def evaluate_response(question, final_response, expected_response):
        """Evaluate a single response against expected response"""
        pass


    # TODO: Generate a comprehensive evaluation report
    # Calculate overall scores and metrics
    # Identify strengths and weaknesses
    # Provide recommendations for improvement
    def generate_evaluation_report():
        pass

