"""
Open-source MCP server for the Photonics-GCCE Orchestrator (Leader).

Exposes the multi-agent coordination interface described in the GCCE manuscript:
  - call_agent   : leader-to-specialist delegation (A2A, strictly sequential)
  - call_leader  : dual-leader strategy exchange during inter-group competition

Intentionally NOT included (proprietary / out of paper scope; see mcp/total.py):
  - call_agents_parallel, ask_user, workflow tools, memory tools
  - auto_configure_agent_*, configure_agent_tools, unmount_agent_tools
  - file I/O, fetch_url, and WGallop simulation/optimization/material MCP tools
  - full load_skill / activate_skill implementation (specialist-side; skill content is IP)

Tool bodies return placeholders; the host runtime intercepts and executes real dispatch.
"""

from fastmcp import FastMCP

# Registered specialist names (Methods / Fig. 2)
MATERIAL_AGENT = "Material Agent"
OPTIMIZATION_AGENT = "Optimization Agent"
CODE_AGENT = "Code Agent"


def register_a2a_tools(mcp: FastMCP) -> None:
    @mcp.tool()
    def call_agent(agent_name: str, message: str) -> str:
        """
        Delegate a task to a specialist sub-agent. This is the only way the
        Orchestrator communicates with Material Agent, Optimization Agent, or
        Code Agent.

        Dispatch is strictly sequential: invoke one sub-agent, wait for its
        full response, then dispatch the next. The Orchestrator must not assign
        multiple agents concurrently.

        Include task requirements, known parameters, objectives, constraints,
        and file paths in message, because sub-agents do not share context or
        conversation history. The same sub-task may be re-delegated up to three
        times with refined instructions.

        Args:
            agent_name: Exact registered name, e.g. "Material Agent",
                "Optimization Agent", or "Code Agent".
            message: Natural-language task description with all information
                needed for the sub-agent to work independently.
        Returns:
            The sub-agent's response (intercepted and executed by the host).
        """
        return f"Delegating task to {agent_name}..."

    # call_agents_parallel is deliberately omitted: the GCCE manuscript requires
    # strictly sequential Orchestrator dispatch (Methods).


def register_leader_comm_tools(mcp: FastMCP) -> None:
    @mcp.tool()
    def call_leader(target_leader: str, summary: str) -> str:
        """
        Exchange strategy summaries with the opposing Leader in dual-leader
        GCCE mode (inter-group competition phase).

        Call after completing a design/optimization round when you need the
        peer group's strategy, key findings, and next direction. Do not use
        for casual chat or knowledge queries.

        The summary should cover: current best result, core FOM, key findings,
        and planned next steps. The peer's summary is returned for critique
        along refractive-index fidelity, fabrication robustness, optimization
        adequacy, and physical consistency.

        Args:
            target_leader: Opposing leader id ("Leader_A" or "Leader_B";
                choose the one that is not you).
            summary: Your strategy summary for this competition round.
        Returns:
            The opposing Leader's strategy summary (intercepted by the host).
        """
        return f"Exchanging strategy with {target_leader}..."


def get_mcp_server() -> FastMCP:
    mcp = FastMCP("Photonics-GCCE Orchestrator")
    register_a2a_tools(mcp)
    register_leader_comm_tools(mcp)
    return mcp


if __name__ == "__main__":
    get_mcp_server().run(transport="stdio")
