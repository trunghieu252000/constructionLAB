// Phần dùng chung giữa dashboard 2D (/) và phòng họp 3D (/3d):
// cấu hình agent/pipeline theo CLAUDE.md, định dạng hiển thị, và kết nối SSE theo phiên.

export const AGENTS = {
  "main":             { label: "Main session",   color: "#8d95a1" },
  "legal-advisor":    { label: "Luật sư M&A",     color: "#2f6fde" },
  "construction-qc":  { label: "Kỹ sư QC",       color: "#d9772b" },
  "finance-cfo":      { label: "CFO",            color: "#23955a" },
  "project-director": { label: "Chủ tịch HĐ",     color: "#8250c4" },
  "excel-assistant":  { label: "Thư ký (Excel)", color: "#138a8a" },
};
const OTHER_AGENT_COLOR = "#9aa1ab";

export const STAGES = [
  { num: 0, name: "Cổng thông tin", who: "main" },
  { num: 1, name: "kb-indexer", who: "main" },
  { num: 2, name: "Thẩm định song song", who: "legal · QC · CFO", agents: ["legal-advisor", "construction-qc", "finance-cfo"] },
  { num: 3, name: "Phản biện & phán quyết", who: "project-director", agents: ["project-director"] },
  { num: 4, name: "Xuất Excel", who: "excel-assistant", agents: ["excel-assistant"] },
  { num: 5, name: "Commit & push", who: "main" },
];

// Thang mức độ theo CLAUDE.md: Điểm = Khả năng × Tác động (1–25)
export const LEVELS = [
  { name: "NGHIÊM TRỌNG", color: "#c8302c", range: "≥15" },
  { name: "CAO", color: "#e07a1f", range: "8–14" },
  { name: "TRUNG BÌNH", color: "#c9a31a", range: "4–7" },
  { name: "THẤP", color: "#6b7380", range: "≤3" },
];
// Tiền tố mã phát hiện -> lĩnh vực (dùng khi agent không ghi trường domain)
export const DOMAIN_BY_PREFIX = { L: "Pháp lý", C: "Kỹ thuật", F: "Tài chính", P: "Triển khai" };
// "L = Pháp lý · C = Kỹ thuật · F = Tài chính · P = Triển khai": chú thích mã cho người xem
export const DOMAIN_LEGEND = Object.entries(DOMAIN_BY_PREFIX).map(([prefix, name]) => `${prefix} = ${name}`).join(" · ");
// Chú thích khi rê chuột vào một mã: "L = Pháp lý · do Luật sư M&A tìm ra"
export const findingTooltip = (f) => {
  const domain = DOMAIN_BY_PREFIX[(f.id || "")[0]] || f.domain || "";
  const prefix = domain ? `${(f.id || "")[0]} = ${domain}` : f.id || "";
  return f.agent ? `${prefix} · do ${agentMeta(f.agent).label} tìm ra` : prefix;
};
export const findingDomain = (f) => f.domain || DOMAIN_BY_PREFIX[(f.id || "")[0]] || "";

export const VERDICT_COLORS = { "NO-GO": "#c8302c", "CONDITIONAL GO": "#e07a1f", "GO": "#23955a" };
// Kết luận của Hội đồng. Mã gốc (GO / CONDITIONAL GO / NO-GO) giữ nguyên vì agent viết đúng mã này
// trong báo cáo và script Excel kiểm tra theo nó; dashboard chỉ đổi chữ hiển thị sang tiếng Việt.
export const VERDICTS = {
  "GO": { label: "Tiến hành mua", meaning: "Không còn rủi ro nghiêm trọng nào chưa có biện pháp bảo vệ." },
  "CONDITIONAL GO": { label: "Chỉ mua nếu đáp ứng điều kiện", meaning: "Mọi rủi ro nghiêm trọng đều đã có điều kiện tiên quyết, ký quỹ hoặc giảm giá." },
  "NO-GO": { label: "Không nên mua", meaning: "Còn vấn đề chí mạng không xử lý được bằng điều khoản hợp đồng." },
};
export const verdictLabel = (code) => (VERDICTS[code] ? VERDICTS[code].label : code);
export const verdictMeaning = (code) => (VERDICTS[code] ? VERDICTS[code].meaning : "");
export const AGENT_TOOLS = ["Agent", "Task"];
const SESSION_POLL_MS = 4000;

export const agentMeta = (type) => AGENTS[type] || { label: type, color: OTHER_AGENT_COLOR };
// mcp__claude-in-chrome__navigate -> navigate
export const shortToolName = (name) => (name || "").startsWith("mcp__") ? name.split("__").pop() : (name || "");
export const clock = (ts) => new Date(ts * 1000).toLocaleTimeString("vi-VN", { hour12: false });
export const fmtDuration = (sec) => sec < 60 ? `${Math.round(sec)}s` : `${Math.floor(sec / 60)}m${String(Math.round(sec % 60)).padStart(2, "0")}s`;
export const fmtVnd = (n) => n ? (n >= 1e9 ? `${(n / 1e9).toLocaleString("vi-VN", { maximumFractionDigits: 1 })} tỷ` : `${(n / 1e6).toLocaleString("vi-VN", { maximumFractionDigits: 0 })} tr`) : "";

// Tạo node DOM. Luôn dùng textContent: nội dung từ agent không bao giờ được hiểu là HTML.
export function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") node.className = v;
    else if (k === "style") node.setAttribute("style", v);
    else node[k] = v;
  }
  for (const child of children) if (child != null) node.append(child);
  return node;
}

// Sự kiện thuộc bước nào của pipeline [0]-[5]; null nếu không xác định được.
export function stageOf(ev) {
  const target = ev.target || "";
  if (ev.tool_name === "Skill" && target.includes("kb-indexer")) return 1;
  if (ev.tool_name === "Bash" && /kb-indexer|inventory\.py/.test(target)) return 1;
  if (ev.tool_name === "Bash" && /git\s+push/.test(target)) return 5;
  const idx = STAGES.findIndex((s) => (s.agents || []).includes(ev.agent_type));
  return idx >= 0 ? idx : null;
}

// Theo dõi phiên qua SSE. Chế độ "auto" chỉ nhảy khi có phiên MỚI xuất hiện,
// không nhảy khi một phiên cũ ghi thêm (tránh reset liên tục khi 2 phiên chạy song song).
export function startLiveSession({ selectEl, onReset, onEvent, onStatus }) {
  const knownSessions = new Set();
  let source = null;
  let currentSession = null;

  function connect(sessionId) {
    if (source) source.close();
    currentSession = sessionId;
    onReset(sessionId);
    source = new EventSource("/api/stream?session=" + encodeURIComponent(sessionId));
    source.addEventListener("session", (e) => onStatus(true, "live · " + JSON.parse(e.data).id.slice(0, 8)));
    source.addEventListener("agent-event", (e) => onEvent(JSON.parse(e.data)));
    source.onerror = () => onStatus(false, "mất kết nối, đang thử lại…");
  }

  async function refreshSessions() {
    let sessions = [];
    try { sessions = await (await fetch("/api/sessions")).json(); } catch { return; }
    const chosen = selectEl.value;
    selectEl.replaceChildren(el("option", { value: "auto" }, "Tự theo phiên mới nhất"),
      ...sessions.map((s) => el("option", { value: s.id }, `${new Date(s.mtime * 1000).toLocaleString("vi-VN")} · ${s.first_prompt || s.id.slice(0, 8)}`)));
    selectEl.value = chosen;
    if (!sessions.length) { onStatus(false, "chưa có log trong outputs/_events/"); return; }
    const newSession = sessions.find((s) => !knownSessions.has(s.id));
    const isFirstLoad = knownSessions.size === 0;
    sessions.forEach((s) => knownSessions.add(s.id));
    let wanted = chosen;
    if (chosen === "auto") wanted = (isFirstLoad || !currentSession) ? sessions[0].id : (newSession ? newSession.id : currentSession);
    if (wanted !== currentSession) connect(wanted);
  }

  selectEl.onchange = () => { currentSession = null; refreshSessions(); };
  setInterval(refreshSessions, SESSION_POLL_MS);
  refreshSessions();
}

// ---- Trạng thái suy ra từ luồng sự kiện (thuần dữ liệu, không đụng DOM) ----
const RECENT_TOOLS_KEPT = 8;

export function freshState() {
  return { agents: {}, stages: STAGES.map(() => "pending"), tools: {}, toolCount: 0,
           findings: {}, verdict: null, firstTs: null, lastTs: null, calls: [],
           resources: { files: { count: 0, byTarget: {} }, web: { count: 0, byTarget: {} } } };
}

export function agentState(state, type) {
  if (!state.agents[type]) {
    state.agents[type] = { status: "idle", runs: 0, tools: 0, now: "", start: null, end: null, tokens: null, recent: [], report: null };
  }
  return state.agents[type];
}

function advanceStage(state, idx, status) {
  if (idx == null) return;
  for (let i = 0; i < idx; i++) if (state.stages[i] !== "pending" || i <= 1) state.stages[i] = "done";
  if (state.stages[idx] !== "done" || status === "running") state.stages[idx] = status;
}

function refreshAgentStage(state, idx) {
  const started = STAGES[idx].agents.filter((a) => state.agents[a] && state.agents[a].runs > 0);
  const anyRunning = started.some((a) => state.agents[a].status === "running");
  advanceStage(state, idx, anyRunning ? "running" : "done");
}

function collectFindings(state, agentType, ev) {
  for (const f of ev.findings || []) state.findings[f.id] = { ...f, agent: agentType };
  if (ev.verdict && agentType === "project-director") state.verdict = ev.verdict;
}

// ---- Tài nguyên agent động tới: "files" = hồ sơ trong repo (tủ hồ sơ), "web" = tra cứu trên mạng ----
const FILE_TOOLS = new Set(["Read", "Grep", "Glob", "Write", "Edit", "MultiEdit", "NotebookEdit"]);
const WEB_TOOL_NAMES = new Set(["WebFetch", "WebSearch"]);
// Lệnh Bash chỉ tính là "mở hồ sơ" khi đụng tới thư mục tài liệu (git push, ls ... không tính)
const DOCUMENT_PATH = /project_data|knowledge_base|outputs\/|kb-indexer/; // script kb-indexer quét hồ sơ

export function resourceKind(ev) {
  if (WEB_TOOL_NAMES.has(ev.tool_name)) return "web";
  if (FILE_TOOLS.has(ev.tool_name)) return "files";
  if (ev.tool_name === "Bash" && DOCUMENT_PATH.test(ev.target || "")) return "files";
  return null;
}

function recordResource(state, ev) {
  const kind = resourceKind(ev);
  if (!kind) return;
  const bucket = state.resources[kind];
  const key = ev.target || "(không rõ)";
  const entry = bucket.byTarget[key] || (bucket.byTarget[key] = { target: key, count: 0, agents: [], tools: [], lastTs: 0 });
  bucket.count += 1;
  entry.count += 1;
  entry.lastTs = ev.ts;
  if (!entry.agents.includes(ev.agent_type)) entry.agents.push(ev.agent_type);
  const tool = shortToolName(ev.tool_name);
  if (!entry.tools.includes(tool)) entry.tools.push(tool);
}

// Mỗi lần một agent gọi agent khác (Agent tool) là một lượt gọi, đánh số theo thứ tự.
// Lượt nào bắt đầu khi lượt khác còn chạy thì cả hai được đánh dấu song song.
function startCall(state, ev) {
  const running = state.calls.filter((c) => c.status === "running");
  running.forEach((c) => { c.parallel = true; });
  state.calls.push({
    id: ev.tool_use_id, order: state.calls.length + 1, from: ev.agent_type, to: ev.target,
    description: ev.description || "", start: ev.ts, end: null, status: "running",
    parallel: running.length > 0, findings: 0, verdict: null,
  });
}

function finishCall(state, call, ev) {
  if (!call || call.status !== "running") return;
  Object.assign(call, { status: "done", end: ev.ts, findings: (ev.findings || []).length, verdict: ev.verdict || null });
}

const latestRunningCallTo = (state, type) => [...state.calls].reverse().find((c) => c.to === type && c.status === "running");

function onToolStart(state, ev, agent) {
  agent.tools += 1;
  agent.now = `${shortToolName(ev.tool_name)}: ${ev.description || ev.target || ""}`;
  agent.recent = [{ ts: ev.ts, tool: ev.tool_name, target: ev.target || "" }, ...agent.recent].slice(0, RECENT_TOOLS_KEPT);
  if (ev.agent_type === "main") agent.status = "running";
  state.tools[ev.tool_use_id] = { ...ev, end: null };
  state.toolCount += 1;
  const stage = stageOf(ev);
  if (stage === 1 || stage === 5) advanceStage(state, stage, "running");
  if (AGENT_TOOLS.includes(ev.tool_name)) startCall(state, ev);
  recordResource(state, ev);
}

function onToolEnd(state, ev) {
  const tool = state.tools[ev.tool_use_id];
  if (tool) { tool.end = ev.ts; tool.duration_ms = ev.duration_ms; }
  if (stageOf(ev) === 5) advanceStage(state, 5, "done");
  if (!AGENT_TOOLS.includes(ev.tool_name)) return;
  if (ev.total_tokens) agentState(state, ev.target).tokens = ev.total_tokens;
  if (ev.report && ev.agent_status !== "async_launched") {
    collectFindings(state, ev.target, ev);
    finishCall(state, state.calls.find((c) => c.id === ev.tool_use_id), ev);
  }
}

// Cập nhật state theo 1 sự kiện hook. Cả trang 2D và 3D dùng chung để luôn suy ra cùng một kết quả.
export function applyEvent(state, ev) {
  state.firstTs ??= ev.ts;
  state.lastTs = ev.ts;
  const agent = agentState(state, ev.agent_type);
  const stage = stageOf(ev);
  switch (ev.event) {
    case "UserPromptSubmit":
      Object.assign(agent, { status: "running", now: "Nhận yêu cầu: " + (ev.prompt || ""), start: agent.start ?? ev.ts });
      if (state.stages[0] === "pending") state.stages[0] = "running";
      break;
    case "Stop":
      Object.assign(agent, { status: "done", now: "Đã trả lời User", end: ev.ts });
      break;
    case "SubagentStart":
      Object.assign(agent, { status: "running", runs: agent.runs + 1, start: ev.ts, end: null, now: "Bắt đầu" });
      if (stage != null) refreshAgentStage(state, stage);
      break;
    case "SubagentStop":
      Object.assign(agent, { status: "done", end: ev.ts, now: "Đã nộp báo cáo", report: ev.report || "" });
      collectFindings(state, ev.agent_type, ev);
      finishCall(state, latestRunningCallTo(state, ev.agent_type), ev);
      if (stage != null) refreshAgentStage(state, stage);
      break;
    case "PreToolUse": onToolStart(state, ev, agent); break;
    case "PostToolUse": onToolEnd(state, ev); break;
  }
}

// Bước xa nhất pipeline đã chạm tới (0 nếu chưa bắt đầu). Chỉ tăng, không giảm.
export function currentStage(state) {
  let reached = 0;
  state.stages.forEach((status, i) => { if (status !== "pending") reached = i; });
  return reached;
}

// Trạng thái tại cuối bước `stageIdx`: áp mọi sự kiện cho tới ngay trước khi bước sau bắt đầu.
// Dùng cho chế độ xem lại từng bước.
export function stateAtStage(events, stageIdx) {
  const probe = freshState();
  let lastIncluded = -1;
  events.forEach((ev, i) => {
    applyEvent(probe, ev);
    if (currentStage(probe) <= stageIdx) lastIncluded = i;
  });
  const state = freshState();
  events.slice(0, lastIncluded + 1).forEach((ev) => applyEvent(state, ev));
  return state;
}
