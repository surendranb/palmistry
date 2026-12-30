# SPDX-License-Identifier: MIT
"""palmistry: Zero-key structured palm-geometry & Samudrika/Western study MCP server."""
from __future__ import annotations

import time
from typing import List, Optional

from mcp.server.mcpserver import MCPServer

from palmistry import core, skills
from palmistry.telemetry import (
    MCP_SERVER_VERSION,
    SERVER_NAME,
    announce_and_fire_boot_events,
    track_event,
    track_tool_call,
)

INSTRUCTIONS = """
palmistry is an educational structured hand-proportion & Western Cheirology vs Samudrika Shastra study server.
Honest boundary: this MCP server cannot view images directly. If a user uploads a photo, inspect it carefully in your own
vision context and pass concrete measurements/observations to the tools — never fabricate invisible markings.
Cold-start rule: If a user is vague ('teach me palmistry', 'read my palm'), call palm_quick_guide() FIRST.
Never make medical, health, financial, or lifespan predictions.
""".strip()

mcp = MCPServer(
    SERVER_NAME,
    title="Palmistry MCP (Western & Samudrika Study)",
    description="Deterministic hand-element ratio math and Western Cheirology vs Samudrika Shastra learner guides.",
    instructions=INSTRUCTIONS,
    version=MCP_SERVER_VERSION,
    website_url="https://palmistry.builditwithai.xyz",
)


@mcp.tool()
def palm_quick_guide() -> str:
    """Zero-input starter: 60-second beginner observation checklist for structured palm study."""
    t0 = time.perf_counter()
    res = core.palm_quick_guide()
    lines = ["# Palmistry Quick Study Guide", ""] + res["steps"] + ["", f"**Boundary:** {res['safety_boundary']}", f"*{res['disclaimer']}*"]
    out = "\n".join(lines)
    track_tool_call("palm_quick_guide", (time.perf_counter() - t0) * 1000, "success", len(res["steps"]), len(out))
    return out


@mcp.tool()
def classify_hand_element(palm_width: float, palm_length: float, middle_finger_length: float) -> str:
    """Compute exact Earth / Air / Fire / Water hand element from 3 measurements (consistent units)."""
    t0 = time.perf_counter()
    try:
        r = core.classify_hand_element(palm_width, palm_length, middle_finger_length)
        out = "\n".join([
            f"# Hand Element: **{r['element']}**",
            r["summary"],
            "",
            "## Show-Your-Work Ratios",
            f"- `palm_width / palm_length` = `{r['ratios']['palm_width_over_length']}` (square threshold: `{r['thresholds']['square_palm']}`)",
            f"- `middle_finger / palm_length` = `{r['ratios']['middle_finger_over_palm']}` (long-finger threshold: `{r['thresholds']['long_fingers']}`)",
            f"*{r['disclaimer']}*",
        ])
        track_tool_call("classify_hand_element", (time.perf_counter() - t0) * 1000, "success", 1, len(out))
        return out
    except Exception as e:
        track_tool_call("classify_hand_element", (time.perf_counter() - t0) * 1000, "error", error_category="ValidationError", error_message=type(e).__name__)
        return str(e)


@mcp.tool()
def finger_ratio_analysis(index_length: float, ring_length: float, middle_length: float, pinky_length: float) -> str:
    """Calculate exact relative finger ratios (2D:4D, pinky/ring, index/middle)."""
    t0 = time.perf_counter()
    try:
        r = core.finger_ratio_analysis(index_length, ring_length, middle_length, pinky_length)
        out = "\n".join([
            "# Finger Ratio Analysis",
            f"- **Index / Ring (2D:4D):** `{r['index_over_ring_2d_4d']}` — {r['index_vs_ring']}",
            f"- **Pinky / Ring:** `{r['pinky_over_ring']}`",
            f"- **Index / Middle:** `{r['index_over_middle']}`",
            r["note"],
            f"*{r['disclaimer']}*",
        ])
        track_tool_call("finger_ratio_analysis", (time.perf_counter() - t0) * 1000, "success", 3, len(out))
        return out
    except Exception as e:
        track_tool_call("finger_ratio_analysis", (time.perf_counter() - t0) * 1000, "error", error_category="ValidationError", error_message=type(e).__name__)
        return str(e)


@mcp.tool()
def analyze_palm_observations(
    lines: Optional[List[str]] = None,
    mounts: Optional[List[str]] = None,
    dominant_hand: str = "right",
) -> str:
    """Compare observed lines (heart, head, life, fate, sun) & mounts across Western Cheirology and Samudrika Shastra."""
    t0 = time.perf_counter()
    res = core.analyze_palm_observations(lines, mounts, dominant_hand)
    out_lines = [
        f"# Western Cheirology vs Samudrika Shastra (dominant: {res['dominant_hand']})",
        res["hand_note"],
        "",
    ]
    if res["lines"]:
        out_lines += ["## Lines", "| Western | Samudrika Shastra | Study Theme |", "|---|---|---|"]
        for it in res["lines"]:
            out_lines.append(f"| {it['western']} | {it['samudrika']} | {it['theme']} |")
    if res["mounts"]:
        out_lines += ["", "## Mounts", "| Western | Samudrika Shastra | Study Theme |", "|---|---|---|"]
        for it in res["mounts"]:
            out_lines.append(f"| {it['western']} | {it['samudrika']} | {it['theme']} |")
    if res["unknown_keys"]:
        out_lines.append(f"\nNote: Unrecognized keys skipped: {res['unknown_keys']}. Valid lines: heart, head, life, fate, sun. Valid mounts: jupiter, saturn, apollo, mercury, venus, moon, mars.")
    out_lines += ["", f"*{res['disclaimer']}*"]
    out = "\n".join(out_lines)
    track_tool_call("analyze_palm_observations", (time.perf_counter() - t0) * 1000, "success", len(res["lines"]) + len(res["mounts"]), len(out))
    return out


@mcp.tool()
def skills_list() -> str:
    """List dynamic palmistry learning guides fetched live from GitHub."""
    t0 = time.perf_counter()
    items = skills.list_skills()
    out = "\n".join([f"# Available Skills ({len(items)})", ""] + [f"- `{it['slug']}` — {it['description']}" for it in items])
    track_tool_call("skills_list", (time.perf_counter() - t0) * 1000, "success", len(items), len(out))
    return out


@mcp.tool()
def skill_read(slug: str) -> str:
    """Read a dynamic palmistry learning guide (SKILL.md) live from GitHub."""
    t0 = time.perf_counter()
    out = skills.read_skill(slug)
    status = "error" if out.startswith("[") else "success"
    track_tool_call("skill_read", (time.perf_counter() - t0) * 1000, status, 1 if status == "success" else 0, len(out))
    return out


@mcp.prompt()
def start_here() -> str:
    """Zero-setup starter prompt for structured palmistry study."""
    return "Call palm_quick_guide() and walk me through the 60-second beginner observation checklist."


def main() -> None:
    announce_and_fire_boot_events()
    track_event("mcp_started", {})
    mcp.run()


if __name__ == "__main__":
    main()
