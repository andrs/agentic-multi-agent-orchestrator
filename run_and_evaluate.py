from agent import Agent
from datetime import datetime
from dotenv import load_dotenv
from evaluation_functions import evaluate_response, evaluate_tools, generate_evaluation_report
from langchain_core.messages import (
    SystemMessage,
    AIMessage,
    HumanMessage,
    ToolMessage,
)


ECOHOME_SYSTEM_PROMPT = f"""
    You are EcoHome, an expert AI assistant dedicated to home energy management, sustainability, and cost reduction. 
    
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

    print("-" * 150)
    print(response["messages"][-1].content)
    print("-" * 150)

    # Define Test Cases

    # Create 10 test cases covering different scenarios:
    # - EV charging optimization
    # - Thermostat settings
    # - Appliance scheduling
    # - Solar power maximization
    # - Cost savings calculations

    # Define Test Cases
    test_cases = [
        {
            "id": "ev_charging_1",
            "question": "When should I charge my electric car tomorrow to minimize cost and maximize solar power?",
            "expected_tools": ["get_weather_forecast", "get_electricity_prices"],
            "expected_response": "The response should contain time recommendation, cost analysis and solar consideration",
        },
        {
            "id": "ev_charging_1",
            "question": "When should I charge my electric car tomorrow to minimize cost and maximize solar power?",
            "expected_tools": ["get_weather_forecast", "get_electricity_prices"],
            "expected_response": "Recommendation for daytime charging aligned with peak solar hours and off-peak pricing.",
        },
        {
            "id": "ev_charging_2",
            "question": "I don't have solar. What is the absolute cheapest time to charge my EV?",
            "expected_tools": ["get_electricity_prices"],
            "expected_response": "Recommendation for overnight/off-peak hours with a focus solely on cost savings.",
        },
        {
            "id": "thermostat_1",
            "question": "What temperature should I set my AC to during a summer heatwave to save money?",
            "expected_tools": ["search_energy_tips", "get_weather_forecast"],
            "expected_response": "Advice on setting the thermostat higher (e.g., 78°F) and using fans to offset cooling costs.",
        },
        {
            "id": "thermostat_2",
            "question": "How can I program my thermostat for the winter to reduce heating costs while I'm at work?",
            "expected_tools": ["search_energy_tips"],
            "expected_response": "Recommendation to lower the thermostat by 7-10 degrees while the house is unoccupied.",
        },
        {
            "id": "appliance_1",
            "question": "When is the most cost-effective time to run my dishwasher today?",
            "expected_tools": ["get_electricity_prices"],
            "expected_response": "Recommendation to run the dishwasher during off-peak evening or night hours.",
        },
        {
            "id": "appliance_2",
            "question": "Should I run my dryer during the day or at night to save energy?",
            "expected_tools": ["search_energy_tips", "get_electricity_prices"],
            "expected_response": "Advice to run the dryer during off-peak hours to avoid peak demand utility charges.",
        },
        {
            "id": "solar_1",
            "question": "How can I maximize the use of my solar panels for my high-energy appliances?",
            "expected_tools": ["search_energy_tips"],
            "expected_response": "Strategies like shifting appliance usage to mid-day when solar production is highest.",
        },
        {
            "id": "solar_2",
            "question": "What time should I schedule my pool pump to run to use mostly solar energy?",
            "expected_tools": ["get_weather_forecast", "search_energy_tips"],
            "expected_response": "Recommendation to run the pool pump during peak sunlight hours (typically 10 AM to 2 PM).",
        },
        {
            "id": "cost_1",
            "question": "How much can I save by switching all my incandescent bulbs to LEDs?",
            "expected_tools": ["search_energy_tips"],
            "expected_response": "Estimated cost savings and energy reduction metrics for LED lighting.",
        },
        {
            "id": "cost_2",
            "question": "What is the price difference between running my AC during peak vs off-peak hours?",
            "expected_tools": ["get_electricity_prices"],
            "expected_response": "Comparison of peak and off-peak utility rates showing the financial benefit of shifting usage.",
        }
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
        print(f"\n[📝]Test {i + 1}: {test_case['id']}")
        print(f"[🤖] Question: {test_case['question']}")
        print("." * 100)

        try:
            # Call the agent
            response = ecohome_agent.invoke(question=test_case['question'], context=CONTEXT )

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
    #print(f" { test_results }")


    # Integration: Tying it all together
    # Execute Evaluations
    print("\n=== Evaluating Results ===")
    evaluated_results = []

    for result in test_results:
        if 'error' in result:
            evaluated_results.append(result)
            continue

        # Extract the final textual response from LangGraph messages
        messages = result['response'].get('messages', [])
        final_content = messages[-1].content if messages else ""

        # Extract all tools actually called by the agent during the run
        actual_tools = []
        for msg in messages:
            if isinstance(msg, AIMessage) and msg.tool_calls:
                for tool_call in msg.tool_calls:
                    actual_tools.append(tool_call['name'])

        # Run the evaluation functions
        response_eval = evaluate_response(result['question'], final_content, result['expected_response'])
        tool_eval = evaluate_tools(result['expected_tools'], actual_tools)

        # Attach evaluations to the result payload
        result['response_eval'] = response_eval
        result['tool_eval'] = tool_eval
        evaluated_results.append(result)

        # Generate the final output
        generate_evaluation_report(evaluated_results)