// Logic của dashboard, tách khỏi phần vẽ trong index.html để kiểm thử được:
// cấu hình agent/pipeline theo CLAUDE.md, định dạng hiển thị, và kết nối SSE theo phiên.

export const AGENTS = {
  "main":             { label: "Điều phối",       job: "Nhận câu hỏi, giao việc, trả lời bạn",        color: "#8d95a1" },
  "legal-advisor":    { label: "Pháp chế",        job: "Soát pháp lý dự án, đất đai, hợp đồng",       color: "#2f6fde" },
  "construction-qc":  { label: "Kỹ sư xây dựng",  job: "Soát chất lượng, chi phí làm nốt công trình", color: "#d9772b" },
  "finance-cfo":      { label: "Tài chính",       job: "Soát giá mua, nợ ẩn, dòng tiền, thuế",        color: "#23955a" },
  "project-director": { label: "Giám đốc dự án",  job: "Bắt lỗi 3 báo cáo trên và ra kết luận",       color: "#8250c4" },
  "excel-assistant":  { label: "Trợ lý",          job: "Gom kết quả, xuất file Excel",                color: "#138a8a" },
};
const OTHER_AGENT_COLOR = "#9aa1ab";

export const STAGES = [
  { num: 0, name: "Hỏi làm rõ", who: "Điều phối" },
  { num: 1, name: "Kiểm kho luật & hồ sơ", who: "Điều phối" },
  { num: 2, name: "Thẩm định song song", who: "Pháp chế · Kỹ sư · Tài chính", agents: ["legal-advisor", "construction-qc", "finance-cfo"] },
  { num: 3, name: "Phản biện & phán quyết", who: "Giám đốc dự án", agents: ["project-director"] },
  { num: 4, name: "Xuất Excel", who: "Trợ lý", agents: ["excel-assistant"] },
  { num: 5, name: "Kiểm trích dẫn & trả lời", who: "Điều phối" },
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
// Chú thích khi rê chuột vào một mã: "L = Pháp lý · do Pháp chế tìm ra"
export const findingTooltip = (f) => {
  const domain = DOMAIN_BY_PREFIX[(f.id || "")[0]] || f.domain || "";
  const prefix = domain ? `${(f.id || "")[0]} = ${domain}` : f.id || "";
  return f.agent ? `${prefix} · do ${agentMeta(f.agent).label} tìm ra` : prefix;
};
export const findingDomain = (f) => f.domain || DOMAIN_BY_PREFIX[(f.id || "")[0]] || "";

// Phần nào của một phát hiện chưa đứng vững: không có hồ sơ chứng minh, hoặc căn cứ luật chưa xác minh.
export function proofGaps(f) {
  const gaps = [];
  if (!f.evidence || /KHÔNG CÓ TÀI LIỆU/i.test(f.evidence)) gaps.push("Chưa có hồ sơ");
  if (!f.legal_basis || /KHO CHƯA CÓ|CẦN XÁC MINH/i.test(f.legal_basis)) gaps.push("Chưa có căn cứ luật");
  return gaps;
}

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

// Windows không có Git Bash thì Claude Code dùng PowerShell thay cho Bash.
const SHELL_TOOLS = new Set(["Bash", "PowerShell"]);

// Sự kiện thuộc bước nào của pipeline [0]-[5]; null nếu không xác định được.
export function stageOf(ev) {
  const target = ev.target || "";
  if (ev.tool_name === "Skill" && target.includes("kb-indexer")) return 1;
  if (SHELL_TOOLS.has(ev.tool_name) && /kb-indexer|inventory\.py|kiem_ke\.py/.test(target)) return 1;
  const idx = STAGES.findIndex((s) => (s.agents || []).includes(ev.agent_type));
  return idx >= 0 ? idx : null;
}

// Theo dõi phiên qua SSE. Chế độ "auto" chỉ nhảy khi có phiên MỚI xuất hiện,
// không nhảy khi một phiên cũ ghi thêm (tránh reset liên tục khi 2 phiên chạy song song).
export function startLiveSession({ selectEl, onReset, onEvent, onStatus }) {
  const knownSessions = new Set();
  let source = null;
  let requested = new URLSearchParams(location.search).get("session"); // mở thẳng một phiên: /?session=<id>
  let currentSession = null;

  function connect(sessionId) {
    if (source) source.close();
    currentSession = sessionId;
    onReset(sessionId);
    source = new EventSource("/api/stream?session=" + encodeURIComponent(sessionId));
    source.addEventListener("session", () => onStatus(true, "đang cập nhật"));
    source.addEventListener("agent-event", (e) => onEvent(JSON.parse(e.data)));
    source.onerror = () => onStatus(false, "mất kết nối, đang thử lại…");
  }

  async function refreshSessions() {
    let sessions = [];
    try { sessions = await (await fetch("/api/sessions")).json(); } catch { return; }
    let chosen = selectEl.value;
    selectEl.replaceChildren(el("option", { value: "auto" }, "Mới nhất"),
      ...sessions.map((s) => el("option", { value: s.id }, `${new Date(s.mtime * 1000).toLocaleString("vi-VN")} · ${s.first_prompt || s.id.slice(0, 8)}`)));
    if (requested && sessions.some((s) => s.id === requested)) { chosen = requested; requested = null; }
    selectEl.value = chosen;
    if (!sessions.length) { onStatus(false, "chưa có lần thẩm định nào"); return; }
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
export function freshState() {
  return { agents: {}, stages: STAGES.map(() => "pending"), findings: {}, verdict: null, firstTs: null, lastTs: null };
}

export function agentState(state, type) {
  if (!state.agents[type]) {
    state.agents[type] = { status: "idle", runs: 0, tools: 0, now: "", start: null, end: null, tokens: null };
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

function onToolStart(state, ev, agent) {
  agent.tools += 1;
  agent.now = `${shortToolName(ev.tool_name)}: ${ev.description || ev.target || ""}`;
  if (ev.agent_type === "main") agent.status = "running";
  const stage = stageOf(ev);
  if (stage === 1) advanceStage(state, stage, "running");
  // Trợ lý xuất Excel xong mà điều phối còn làm tiếp: đang ở bước cuối (kiểm trích dẫn, soạn câu trả lời)
  if (ev.agent_type === "main" && state.stages[4] === "done" && state.stages[5] === "pending" && !AGENT_TOOLS.includes(ev.tool_name)) advanceStage(state, 5, "running");
}

function onToolEnd(state, ev) {
  if (!AGENT_TOOLS.includes(ev.tool_name)) return;
  if (ev.total_tokens) agentState(state, ev.target).tokens = ev.total_tokens;
  if (ev.report && ev.agent_status !== "async_launched") collectFindings(state, ev.target, ev);
}

// Cập nhật state theo 1 sự kiện hook.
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
      Object.assign(agent, { status: "done", now: "Đã trả lời", end: ev.ts });
      if (state.stages[4] === "done") advanceStage(state, 5, "done");
      break;
    case "SubagentStart":
      Object.assign(agent, { status: "running", runs: agent.runs + 1, start: ev.ts, end: null, now: "Bắt đầu" });
      if (stage != null) refreshAgentStage(state, stage);
      break;
    case "SubagentStop":
      Object.assign(agent, { status: "done", end: ev.ts, now: "Đã nộp báo cáo" });
      collectFindings(state, ev.agent_type, ev);
      if (stage != null) refreshAgentStage(state, stage);
      break;
    case "PreToolUse": onToolStart(state, ev, agent); break;
    case "PostToolUse": onToolEnd(state, ev); break;
  }
}
