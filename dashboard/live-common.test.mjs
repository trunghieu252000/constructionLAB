// Test logic suy ra trạng thái pipeline dùng chung cho dashboard 2D và 3D.
// Chạy: node --test "dashboard/*.test.mjs"
import { test } from "node:test";
import assert from "node:assert/strict";
import { applyEvent, freshState, stageOf, shortToolName, currentStage, stateAtStage, verdictLabel, verdictMeaning, findingDomain, findingTooltip, DOMAIN_LEGEND, resourceKind } from "./static/live-common.js";

function run(events) {
  const state = freshState();
  events.forEach((ev, i) => applyEvent(state, { ts: 100 + i, agent_type: "main", ...ev }));
  return state;
}

test("stageOf maps tools and agents to pipeline steps", () => {
  assert.equal(stageOf({ tool_name: "Skill", target: "kb-indexer" }), 1);
  assert.equal(stageOf({ tool_name: "Bash", target: ".venv/bin/python .claude/skills/kb-indexer/inventory.py" }), 1);
  assert.equal(stageOf({ tool_name: "Bash", target: "git push -u origin HEAD" }), 5);
  assert.equal(stageOf({ agent_type: "finance-cfo" }), 2);
  assert.equal(stageOf({ agent_type: "project-director" }), 3);
  assert.equal(stageOf({ agent_type: "Explore" }), null);
});

test("stage 2 stays running until every started parallel agent has stopped", () => {
  const state = run([
    { event: "UserPromptSubmit", prompt: "thẩm định" },
    { event: "SubagentStart", agent_type: "legal-advisor" },
    { event: "SubagentStart", agent_type: "finance-cfo" },
    { event: "SubagentStop", agent_type: "legal-advisor", report: "" },
  ]);
  assert.deepEqual(state.stages.slice(0, 3), ["done", "done", "running"]);

  applyEvent(state, { ts: 200, event: "SubagentStop", agent_type: "finance-cfo", report: "" });
  assert.equal(state.stages[2], "done");
});

test("subagent tool calls are counted on that agent, not on main", () => {
  const state = run([
    { event: "SubagentStart", agent_type: "construction-qc" },
    { event: "PreToolUse", agent_type: "construction-qc", tool_name: "Read", tool_use_id: "t1", target: "project_data/a.pdf" },
    { event: "PostToolUse", agent_type: "construction-qc", tool_name: "Read", tool_use_id: "t1", duration_ms: 40 },
  ]);
  assert.equal(state.agents["construction-qc"].tools, 1);
  assert.equal(state.agents["construction-qc"].recent[0].target, "project_data/a.pdf");
  assert.equal(state.tools.t1.duration_ms, 40);
  assert.equal(state.agents.main, undefined);
});

test("findings from reports are collected and only the director sets the verdict", () => {
  const finding = { id: "L-01", score: 20, level: "NGHIÊM TRỌNG" };
  const state = run([
    { event: "SubagentStop", agent_type: "legal-advisor", report: "x", findings: [finding], verdict: "GO" },
  ]);
  assert.equal(state.findings["L-01"].agent, "legal-advisor");
  assert.equal(state.verdict, null);

  applyEvent(state, { ts: 300, event: "SubagentStop", agent_type: "project-director", report: "y", findings: [], verdict: "NO-GO" });
  assert.equal(state.verdict, "NO-GO");
});

test("background agent launch does not double-count findings, token totals are kept", () => {
  const state = run([
    { event: "PostToolUse", tool_name: "Agent", tool_use_id: "a1", target: "finance-cfo", agent_status: "async_launched", report: "", findings: [{ id: "F-01" }] },
    { event: "PostToolUse", tool_name: "Agent", tool_use_id: "a2", target: "finance-cfo", agent_status: "completed", total_tokens: 4321, report: "r", findings: [{ id: "F-02" }] },
  ]);
  assert.deepEqual(Object.keys(state.findings), ["F-02"]);
  assert.equal(state.agents["finance-cfo"].tokens, 4321);
});

test("git push marks the final step running then done", () => {
  const state = run([{ event: "PreToolUse", tool_name: "Bash", tool_use_id: "g", target: "git push origin HEAD" }]);
  assert.equal(state.stages[5], "running");
  applyEvent(state, { ts: 400, agent_type: "main", event: "PostToolUse", tool_name: "Bash", tool_use_id: "g", target: "git push origin HEAD" });
  assert.equal(state.stages[5], "done");
});

test("shortToolName strips the MCP server prefix", () => {
  assert.equal(shortToolName("mcp__claude-in-chrome__navigate"), "navigate");
  assert.equal(shortToolName("Read"), "Read");
  assert.equal(shortToolName(undefined), "");
});

test("currentStage reports the furthest step reached", () => {
  const state = freshState();
  assert.equal(currentStage(state), 0);
  applyEvent(state, { ts: 1, agent_type: "finance-cfo", event: "SubagentStart" });
  assert.equal(currentStage(state), 2);
});

test("stateAtStage stops right before the next step starts", () => {
  const events = [
    { ts: 1, agent_type: "main", event: "UserPromptSubmit", prompt: "x" },
    { ts: 2, agent_type: "legal-advisor", event: "SubagentStart" },
    { ts: 3, agent_type: "legal-advisor", event: "SubagentStop", report: "r", findings: [{ id: "L-01", score: 20 }] },
    { ts: 4, agent_type: "project-director", event: "SubagentStart" },
    { ts: 5, agent_type: "project-director", event: "SubagentStop", report: "r", findings: [{ id: "P-01" }], verdict: "NO-GO" },
  ];

  const atStage0 = stateAtStage(events, 0);
  assert.equal(atStage0.agents["legal-advisor"], undefined);

  const atStage2 = stateAtStage(events, 2);
  assert.deepEqual(Object.keys(atStage2.findings), ["L-01"]);
  assert.equal(atStage2.agents["project-director"], undefined);
  assert.equal(atStage2.verdict, null);

  const atStage3 = stateAtStage(events, 3);
  assert.equal(atStage3.verdict, "NO-GO");
});

test("agent calls are numbered in order, parallel ones flagged, closed by the callee's report", () => {
  const state = run([
    { event: "PreToolUse", tool_name: "Agent", tool_use_id: "c1", target: "legal-advisor", description: "Pháp lý" },
    { event: "PreToolUse", tool_name: "Agent", tool_use_id: "c2", target: "finance-cfo", description: "Tài chính" },
    { event: "SubagentStop", agent_type: "legal-advisor", report: "r", findings: [{ id: "L-01" }, { id: "L-02" }] },
    { event: "SubagentStop", agent_type: "finance-cfo", report: "r", findings: [] },
    { event: "PreToolUse", tool_name: "Agent", tool_use_id: "c3", target: "project-director" },
    { event: "SubagentStop", agent_type: "project-director", report: "r", findings: [], verdict: "NO-GO" },
  ]);

  assert.deepEqual(state.calls.map((c) => [c.order, c.from, c.to, c.status]), [
    [1, "main", "legal-advisor", "done"], [2, "main", "finance-cfo", "done"], [3, "main", "project-director", "done"],
  ]);
  assert.deepEqual(state.calls.map((c) => c.parallel), [true, true, false]);
  assert.equal(state.calls[0].findings, 2);
  assert.equal(state.calls[2].verdict, "NO-GO");
});

test("a re-run of the same agent closes the newest open call, not the old one", () => {
  const state = run([
    { event: "PreToolUse", tool_name: "Agent", tool_use_id: "a", target: "construction-qc" },
    { event: "SubagentStop", agent_type: "construction-qc", report: "r" },
    { event: "PreToolUse", tool_name: "Agent", tool_use_id: "b", target: "construction-qc" },
  ]);
  assert.deepEqual(state.calls.map((c) => c.status), ["done", "running"]);
  applyEvent(state, { ts: 500, agent_type: "construction-qc", event: "SubagentStop", report: "r2" });
  assert.equal(state.calls[1].status, "done");
});

test("verdict codes keep their meaning but display in Vietnamese", () => {
  assert.equal(verdictLabel("NO-GO"), "Không nên mua");
  assert.equal(verdictLabel("CONDITIONAL GO"), "Chỉ mua nếu đáp ứng điều kiện");
  assert.equal(verdictLabel("GO"), "Tiến hành mua");
  assert.equal(verdictLabel("KHÁC"), "KHÁC"); // mã lạ: hiện nguyên văn, không đoán
  assert.match(verdictMeaning("NO-GO"), /chí mạng/);
});

test("finding domain falls back to the id prefix when the agent omits it", () => {
  assert.equal(findingDomain({ id: "L-01" }), "Pháp lý");
  assert.equal(findingDomain({ id: "P-02" }), "Triển khai");
  assert.equal(findingDomain({ id: "C-01", domain: "Kỹ thuật" }), "Kỹ thuật");
  assert.equal(findingDomain({ id: "X-9" }), "");
});

test("domain legend explains every finding prefix", () => {
  assert.equal(DOMAIN_LEGEND, "L = Pháp lý · C = Kỹ thuật · F = Tài chính · P = Triển khai");
});

test("finding tooltip names the domain and the agent who found it", () => {
  assert.equal(findingTooltip({ id: "L-01", agent: "legal-advisor" }), "L = Pháp lý · do Luật sư M&A tìm ra");
  assert.equal(findingTooltip({ id: "P-01" }), "P = Triển khai");
});

test("resource kind separates document access, web lookups and everything else", () => {
  assert.equal(resourceKind({ tool_name: "Read", target: "/x/project_data/a.pdf" }), "files");
  assert.equal(resourceKind({ tool_name: "Grep", target: "tiền sử dụng đất" }), "files");
  assert.equal(resourceKind({ tool_name: "Bash", target: ".venv/bin/python extract_text.py project_data/a.pdf" }), "files");
  assert.equal(resourceKind({ tool_name: "Bash", target: "git push -u origin HEAD" }), null);
  assert.equal(resourceKind({ tool_name: "WebFetch", target: "https://vbpl.vn/x" }), "web");
  assert.equal(resourceKind({ tool_name: "Agent", target: "finance-cfo" }), null);
});

test("resources are grouped by target with who opened them and how often", () => {
  const state = run([
    { event: "PreToolUse", agent_type: "legal-advisor", tool_name: "Read", tool_use_id: "1", target: "project_data/a.pdf" },
    { event: "PreToolUse", agent_type: "finance-cfo", tool_name: "Read", tool_use_id: "2", target: "project_data/a.pdf" },
    { event: "PreToolUse", agent_type: "legal-advisor", tool_name: "WebFetch", tool_use_id: "3", target: "https://vbpl.vn/luat" },
    { event: "PreToolUse", tool_name: "Bash", tool_use_id: "4", target: "git push" },
  ]);
  assert.equal(state.resources.files.count, 2);
  assert.deepEqual(state.resources.files.byTarget["project_data/a.pdf"].agents, ["legal-advisor", "finance-cfo"]);
  assert.equal(state.resources.web.count, 1);
  assert.equal(state.resources.web.byTarget["https://vbpl.vn/luat"].tools[0], "WebFetch");
});

test("kb-indexer scripts count as opening the document cabinet", () => {
  assert.equal(resourceKind({ tool_name: "Bash", target: ".venv/bin/python .claude/skills/kb-indexer/inventory.py" }), "files");
});
