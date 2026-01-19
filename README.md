# 🌿 Green Transport MCP Server

A powerful Model Context Protocol (MCP) server that empowers AI agents to calculate, compare, and visualize the environmental impact of various transportation choices.

## ✨ Features

- **Trip Emission Calculation**: Get precise CO2 estimates for individual journeys.
- **Mode Comparison**: Visualize the carbon footprint across petrol, electric, public transit, and active travel.
- **Yearly Impact Analysis**: Understand the long-term cost of commutes, contextualized with trees and long-haul flight equivalents.

## 🚀 Getting Started

### Installation

Ensure you have [uv](https://github.com/astral-sh/uv) installed, then:

```bash
uv add fastmcp
```

### Running the Server

To start the MCP server locally:

```bash
uv run main.py
```

## 🛠️ Tools Available

### 1. `calculate_trip_emissions`
Calculates estimated CO2 emissions for a specific trip distance and mode.
- **Arguments**: `distance_km` (float), `transport_mode` (string)

### 2. `compare_transport_modes`
Provides a side-by-side comparison of all supported transport modes for a given distance.
- **Arguments**: `distance_km` (float)

### 3. `yearly_commute_impact`
Calculates the annual environmental footprint of a regular commute.
- **Arguments**: `distance_km` (float), `transport_mode` (string), `days_per_week` (int, optional)

### 4. `suggest_green_alternatives`
Suggests cleaner travel options and calculates potential CO2/cost savings and health benefits (calories burned).
- **Arguments**: `distance_km` (float), `current_mode` (string)

## 🧪 Testing & Development

### 1. Using MCP Inspector (Web Interface)
The **MCP Inspector** is the best way to verify your tools are working correctly without needing a full LLM client.

1. Run the inspector command:
   ```bash
   npx -y @modelcontextprotocol/inspector uv run main.py
   ```
2. Open the URL provided in the terminal (usually `http://localhost:5173`).
3. Click the **"Tools"** tab.
4. Select a tool (e.g., `suggest_green_alternatives`), enter test values, and click **"Run Tool"**.

### 2. Using FastMCP Dev Mode
`fastmcp` includes a built-in development dashboard:

1. Start the dev server:
   ```bash
   uv run main.py dev
   ```
2. This provides a local interface to inspect the server state, resources, and trigger tools in real-time.

### 3. Claude Desktop Integration
To use this in Claude, add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "green-transport": {
      "command": "uv",
      "args": [
        "--directory",
        "d:/mcp-green-transport",
        "run",
        "main.py"
      ]
    }
  }
}
```

## 📊 Supported Modes

- `Car`
- `Train`
- `Plane`
- `Bus`
- `Bicycle`

---
*Built with ❤️ for a greener planet using [MCP](https://modelcontextprotocol.io).*
