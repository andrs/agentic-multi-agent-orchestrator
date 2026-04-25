# agentic-multi-agent-orchestrator

An AI-powered energy optimization agent that helps customers reduce electricity costs and environmental impact through personalized recommendations.

## Project Overview

EcoHome is a smart-home energy start-up that helps customers with solar panels, electric vehicles, and smart thermostats optimize their energy usage. The Energy Advisor agent provides personalized recommendations about when to run devices to minimize costs and carbon footprint.

### Key Features

- **Weather Integration**: Uses weather forecasts to predict solar generation
- **Dynamic Pricing**: Considers time-of-day electricity prices for cost optimization
- **Historical Analysis**: Queries past energy usage patterns for personalized advice
- **RAG Pipeline**: Retrieves relevant energy-saving tips and best practices
- **Multi-device Optimization**: Handles EVs, HVAC, appliances, and solar systems
- **Cost Calculations**: Provides specific savings estimates and ROI analysis

## Project Structure

```
ecohome_starter/
├── models/
│   ├── __init__.py
│   └── energy.py              # Database models for energy data
├── data/
│   └── documents/
│       ├── tip_device_best_practices.txt
│       └── tip_energy_savings.txt
├── agent.py                    # Main Energy Advisor agent
├── tools.py                    # Agent tools (weather, pricing, database, RAG)
├── requirements.txt            # Python dependencies
├── 01_db_setup.py              # Database setup and sample data
├── 02_rag_setup.py             # RAG pipeline setup
├── 03_agent_evaluation.py      # Agent testing and evaluation
├── 04_agent_run.py             # Running the agent with examples
└── README.md                   # This file
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Environment Variables

Create a `.env` file with your API keys:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the Notebooks

Execute the notebooks in order:

1. **01_db_setup.py** - Set up the database and populate with sample data
2. **02_rag_setup.py** - Configure the RAG pipeline for energy tips
3. **03_agent_evaluation.py** - Test and evaluate the agent
4. **04_agent_run.py** - Run the agent with example scenarios

## Agent Capabilities

### Tools Available

- **Weather Forecast**: Get hourly weather predictions and solar irradiance
- **Electricity Pricing**: Access time-of-day pricing data
- **Energy Usage Query**: Retrieve historical consumption data
- **Solar Generation Query**: Get past solar production data
- **Energy Tips Search**: Find relevant energy-saving recommendations
- **Savings Calculator**: Compute potential cost savings

### Example Questions

The Energy Advisor can answer questions like:

- "When should I charge my electric car tomorrow to minimize cost and maximize solar power?"
- "What temperature should I set my thermostat on Wednesday afternoon if electricity prices spike?"
- "Suggest three ways I can reduce energy use based on my usage history."
- "How much can I save by running my dishwasher during off-peak hours?"

## Database Schema

### Energy Usage Table
- `timestamp`: When the energy was consumed
- `consumption_kwh`: Amount of energy used
- `device_type`: Type of device (EV, HVAC, appliance)
- `device_name`: Specific device name
- `cost_usd`: Cost at time of usage

### Solar Generation Table
- `timestamp`: When the energy was generated
- `generation_kwh`: Amount of solar energy produced
- `weather_condition`: Weather during generation
- `temperature_c`: Temperature at time of generation
- `solar_irradiance`: Solar irradiance level

## Learning Objectives

This project helps students learn:

1. **Database Design**: Creating schemas for energy management systems
2. **API Integration**: Working with external weather and pricing APIs
3. **RAG Implementation**: Building retrieval-augmented generation pipelines
4. **Agent Development**: Creating intelligent agents with tool usage
5. **Evaluation Methods**: Testing and measuring agent performance
6. **Energy Optimization**: Understanding smart home energy management

## Key Technologies

- **LangChain**: Agent framework and tool integration
- **LangGraph**: Agent orchestration and workflow
- **ChromaDB**: Vector database for document retrieval
- **SQLAlchemy**: Database ORM and management
- **OpenAI**: LLM and embeddings
- **SQLite**: Local database storage

## Evaluation Criteria

The agent is evaluated on:

- **Accuracy**: Correct information and calculations
- **Relevance**: Responses address the user's question
- **Completeness**: Comprehensive answers with actionable advice
- **Tool Usage**: Appropriate use of available tools
- **Reasoning**: Clear explanation of recommendations

## Getting Started

1. Clone this repository
2. Install the required dependencies
3. Set up your environment variables
4. Run code  in sequence
5. Test the agent with your own questions

## Contributing

This is a learning project. Feel free to:
- Add new tools and capabilities
- Improve the evaluation metrics
- Enhance the RAG pipeline
- Add more sophisticated optimization algorithms


### Results
```
- 📊 Agent Evaluation Results
  - The EcoHome Agent underwent an automated evaluation using an LLM-as-a-judge approach. 
  - The evaluation tested the agent's ability to answer complex home energy management questions, correctly utilize its tools (RAG database, weather, electricity prices, solar generation), and provide accurate, context-aware recommendations.

- 🏆 Overall Performance Metrics
  - Total Tests Run: 11
  - Execution Failures: 0 (100% System Stability)
  - Average Response Quality: 9.5 / 10
  - Average Tool Accuracy: 100%


- 🧪 Test Categories Covered
  - The agent was successfully evaluated across several real-world scenarios, including:
    - EV Charging Optimization: Balancing overnight cost-savings vs. daytime solar generation.
    - Thermostat Management: AC settings during summer heatwaves and programmable setbacks for winter.
    - Appliance Scheduling: Identifying off-peak hours for dishwashers and dryers.
    - Solar Maximization: Aligning pool pumps and high-energy appliances with peak solar irradiance.
    - Cost Calculations: Comparing peak vs. off-peak utility rates and LED upgrade savings.

- 💡 Key Insights & Strengths
  - Flawless Tool Usage (100%): The agent correctly identified and triggered the necessary tools for every scenario. 
  - It frequently combined tools (e.g., get_weather_forecast + get_electricity_prices + search_energy_tips) to provide highly contextualized answers. 
  - Actionable Recommendations: The agent consistently provided clear, actionable schedules (e.g., "Charge between 11:00 PM and 5:00 AM" or "Run the pool pump from 10:00 AM to 3:00 PM"). 
  - Context Awareness: The agent successfully adapted its advice based on the provided geographic context (San Francisco, CA) and external factors like real-time utility rates and weather conditions.

- 📈 Areas for Improvement
  - While the agent performed exceptionally well (lowest score: 8/10), the evaluation identified a few minor areas for refinement:
  - Numerical Specificity: In general cost-saving queries (like upgrading to LED bulbs), the agent provided great conceptual advice but could improve by offering specific numerical estimates or formulas.
  - Conciseness: In some cases, the agent's responses were highly detailed, but could be slightly more concise to deliver the primary recommendation faster.
```