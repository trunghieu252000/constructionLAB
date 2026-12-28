// Test logic suy ra trạng thái pipeline.
// Chạy: node --test "dashboard/*.test.mjs"
import { test } from "node:test";
import assert from "node:assert/strict";
import { applyEvent, freshState, stageOf, shortToolName, verdictLabel, verdictMeaning, findingDomain, findingTooltip, proofGaps } from "./static/live-common.js";

function run(events) {
  const state = freshState();
  events.forEach((ev, i) => applyEvent(state, { ts: 100 + i, agent_type: "main", ...ev }));
  return state;
}

test("stageOf maps tools and agents to pipeline steps", () => {
  assert.equal(stageOf({ tool_name: "Skill", target: "kb-indexer" }), 1);
  assert.equal(stageOf({ tool_name: "Bash", target: ".venv/bin/python cong_cu/kiem_ke.py" }), 1);
  assert.equal(stageOf({ tool_name: "PowerShell", target: ".venv/bin/python cong_cu/kiem_ke.py" }), 1);
  assert.equal(stageOf({ tool_name: "Bash", target: "git push -u origin HEAD" }), null);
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
    { event: "PreToolUse", agent_type: "construction-qc", tool_name: "Read", tool_use_id: "t1", target: "ho_so_du_an/a.pdf" },
    { event: "PostToolUse", agent_type: "construction-qc", tool_name: "Read", tool_use_id: "t1", duration_ms: 40 },
  ]);
  assert.equal(state.agents["construction-qc"].tools, 1);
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

test("final step runs after Excel and completes when main answers, without any git push", () => {
  const state = run([
    { event: "SubagentStart", agent_type: "excel-assistant" },
    { event: "SubagentStop", agent_type: "excel-assistant", report: "file_xlsx" },
  ]);
  assert.equal(state.stages[5], "pending");
  applyEvent(state, { ts: 400, agent_type: "main", event: "PreToolUse", tool_name: "Bash", tool_use_id: "g", target: "cong_cu/kho.py kiem" });
  assert.equal(state.stages[5], "running");
  applyEvent(state, { ts: 401, agent_type: "main", event: "Stop" });
  assert.equal(state.stages[5], "done");
});

test("main stopping before Excel (e.g. waiting for the user's answers) does not finish the pipeline", () => {
  const state = run([{ event: "UserPromptSubmit", prompt: "thẩm định" }, { event: "Stop" }]);
  assert.equal(state.stages[5], "pending");
  const midway = run([{ event: "SubagentStart", agent_type: "excel-assistant" }, { event: "Stop" }]);
  assert.equal(midway.stages[5], "pending");
});

test("proofGaps names what a finding still lacks", () => {
  assert.deepEqual(proofGaps({ evidence: "“x” (a.pdf, tr. 1)", legal_basis: "“y” (31/2024/QH15, Điều 81)" }), []);
  assert.deepEqual(proofGaps({ evidence: "KHÔNG CÓ TÀI LIỆU", legal_basis: "KHO CHƯA CÓ [CẦN XÁC MINH]" }), ["Chưa có hồ sơ", "Chưa có căn cứ luật"]);
  assert.deepEqual(proofGaps({}), ["Chưa có hồ sơ", "Chưa có căn cứ luật"]);
});

test("shortToolName strips the MCP server prefix", () => {
  assert.equal(shortToolName("mcp__claude-in-chrome__navigate"), "navigate");
  assert.equal(shortToolName("Read"), "Read");
  assert.equal(shortToolName(undefined), "");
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

test("finding tooltip names the domain and the agent who found it", () => {
  assert.equal(findingTooltip({ id: "L-01", agent: "legal-advisor" }), "L = Pháp lý · do Pháp chế tìm ra");
  assert.equal(findingTooltip({ id: "P-01" }), "P = Triển khai");
});
