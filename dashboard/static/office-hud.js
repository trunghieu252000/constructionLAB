// Lớp giao diện phủ trên văn phòng 3D: chip pipeline, thẻ "Bước N/6", panel chi tiết agent.
// Chỉ vẽ DOM từ state; mọi hành động (chuyển bước, chọn agent) đi qua callback của room-3d.js.
import { STAGES, LEVELS, VERDICT_COLORS, agentMeta, shortToolName, clock, fmtDuration, fmtVnd, el, verdictLabel, verdictMeaning, findingDomain, findingTooltip, DOMAIN_LEGEND } from "/static/live-common.js";

// "Kết luận: KHÔNG NÊN MUA [NO-GO]" + một câu giải thích; mã gốc giữ lại để đối chiếu với báo cáo & Excel
function verdictBlock(code, className) {
  return el("div", { class: className, style: `color:${VERDICT_COLORS[code]}` },
    el("div", {}, "Kết luận: ", el("b", {}, verdictLabel(code).toUpperCase()), el("span", { class: "verdict-code" }, code)),
    el("div", { class: "verdict-meaning" }, verdictMeaning(code)));
}

const REPORT_PREVIEW_CHARS = 1500;
const PANEL_RISKS_SHOWN = 10;
const LEVEL_COLOR = Object.fromEntries(LEVELS.map((l) => [l.name, l.color]));
const STATUS_TEXT = { idle: "chờ", running: "đang chạy", done: "xong" };

// Ai được làm nổi ở mỗi bước, và một câu giải thích bước đó cho người xem.
export const STAGE_GUIDE = [
  { focus: ["main"], text: "Main nhận yêu cầu và hỏi User các câu làm rõ trước khi thẩm định." },
  { focus: ["main"], text: "Main cập nhật mục lục kho tri thức và kiểm kê hồ sơ Data Room." },
  { focus: ["legal-advisor", "construction-qc", "finance-cfo"], text: "3 chuyên gia đọc hồ sơ độc lập: pháp lý, kỹ thuật, tài chính." },
  { focus: ["project-director"], text: "Chủ tịch HĐ phản biện chéo 3 báo cáo và ra phán quyết." },
  { focus: ["excel-assistant"], text: "Thư ký chuẩn hoá kết quả và xuất file Excel." },
  { focus: ["main"], text: "Main commit kết quả và trả lời User." },
];

export function renderPipeline(box, { stages, reached, focusStage, onPick }) {
  box.replaceChildren(...STAGES.map((s, i) => {
    const chip = el("button", { class: `stage ${stages[i]}${i === focusStage ? " focus" : ""}`, disabled: i > reached, title: "Xem bước này" }, `[${s.num}] ${s.name}`);
    chip.onclick = () => onPick(i);
    return chip;
  }));
}

function stepStatus({ stage, reached, isLive, stages }) {
  if (!isLive) return { text: "Đang xem lại", cls: "review" };
  if (stages[stage] === "running") return { text: "Đang diễn ra", cls: "running" };
  if (stage < reached || stages[stage] === "done") return { text: "Đã xong", cls: "done" };
  return { text: "Chưa bắt đầu", cls: "" };
}

function agentRow(state, type) {
  const agent = state.agents[type] || { status: "idle", tools: 0, now: "" };
  const meta = agentMeta(type);
  const findings = Object.values(state.findings).filter((f) => f.agent === type).length;
  const stats = [STATUS_TEXT[agent.status], agent.tools ? `${agent.tools} thao tác` : "", findings ? `${findings} phát hiện` : ""].filter(Boolean).join(" · ");
  return el("div", { class: "step-agent" },
    el("span", { class: "who-name", style: `--c:${meta.color}` }, el("i"), meta.label),
    el("span", { class: "step-stats " + agent.status }, stats),
    agent.status === "running" && agent.now ? el("div", { class: "step-now", title: agent.now }, agent.now) : null);
}

export function renderStepCard(box, { state, stage, reached, isLive, isOverview, focusTypes, onPrev, onNext, onPick, onLive, onOverview }) {
  const guide = STAGE_GUIDE[stage];
  const status = stepStatus({ stage, reached, isLive, stages: state.stages });
  const dots = el("span", { class: "dots" }, ...STAGES.map((_, i) => {
    const dot = el("button", { class: `dot-step${i === stage ? " current" : ""}${i <= reached ? " reached" : ""}`, disabled: i > reached, title: STAGES[i].name });
    dot.onclick = () => onPick(i);
    return dot;
  }));
  const prev = el("button", { disabled: stage === 0 }, "◀ Bước trước");
  prev.onclick = onPrev;
  const next = el("button", { disabled: isLive || stage >= reached }, "Bước sau ▶");
  next.onclick = onNext;
  const live = isLive ? null : el("button", { class: "primary" }, "● Theo dõi live");
  if (live) live.onclick = onLive;
  const overview = el("button", { class: isOverview ? "on" : "" }, "⤢ Toàn cảnh");
  overview.onclick = onOverview;
  const verdict = stage === 3 && state.verdict
    ? verdictBlock(state.verdict, "step-verdict") : null;

  box.replaceChildren(...[
    el("div", { class: "step-head" },
      el("b", {}, `Bước ${stage + 1}/${STAGES.length} · ${STAGES[stage].name}`),
      el("span", { class: "step-status " + status.cls }, status.text)),
    el("div", { class: "step-text" }, guide.text),
    ...focusTypes.map((type) => agentRow(state, type)),
    verdict,
    el("div", { class: "step-nav" }, prev, dots, next, el("span", { class: "spacer" }), live, overview),
  ].filter(Boolean));
}

// Panel khi bấm vào tủ hồ sơ / tủ server: liệt kê từng file / trang web, ai mở, mấy lần
export const RESOURCE_INFO = {
  files: { title: "Tủ hồ sơ", unit: "lượt mở", empty: "Chưa agent nào mở hồ sơ.",
           text: "File trong repo mà các agent đã đọc, tìm kiếm hoặc ghi: hồ sơ dự án (project_data/), kho luật (knowledge_base/), kết quả (outputs/)." },
  web: { title: "Tủ server · Web", unit: "lượt tra cứu", empty: "Chưa agent nào tra cứu trên mạng.",
         text: "Trang web và từ khoá các agent đã tra cứu. Đối chiếu với phần nguồn trích dẫn trong báo cáo: mọi căn cứ pháp lý phải có nguồn." },
};
const RESOURCES_SHOWN = 40;
const DOCUMENT_ROOT = /(project_data|knowledge_base|outputs|\.claude|dashboard)\/.*/;

// "/Users/x/…/project_data/01/a.pdf" -> "project_data/01/a.pdf"
function displayTarget(target) {
  const inRepo = target.match(DOCUMENT_ROOT);
  if (inRepo) return inRepo[0];
  if (target.startsWith("/")) return "…/" + target.split("/").slice(-2).join("/");
  return target;
}

function renderResourcePanel(box, { state, resource }) {
  const info = RESOURCE_INFO[resource];
  const bucket = state.resources[resource];
  const entries = Object.values(bucket.byTarget).sort((a, b) => b.lastTs - a.lastTs);
  const rows = entries.slice(0, RESOURCES_SHOWN).map((entry) => el("div", { class: "res-row" },
    el("div", { class: "res-target mono", title: entry.target }, displayTarget(entry.target)),
    el("div", { class: "res-meta" },
      `${entry.count} lần · ${entry.tools.join(", ")} · `,
      ...entry.agents.flatMap((type, i) => [i ? ", " : "", el("span", { class: "who-name inline", style: `--c:${agentMeta(type).color}` }, el("i"), agentMeta(type).label)]))));
  box.replaceChildren(...[
    el("h2", {}, "Đang xem"),
    el("div", { class: "who" }, info.title),
    el("div", { class: "stats" }, `${bucket.count} ${info.unit} · ${entries.length} mục khác nhau`),
    el("div", { class: "risk-help" }, info.text),
    el("h2", {}, "Mới nhất trước"),
    ...(rows.length ? rows : [el("div", { class: "empty" }, info.empty)]),
    entries.length > RESOURCES_SHOWN ? el("div", { class: "empty" }, `… và ${entries.length - RESOURCES_SHOWN} mục nữa`) : null,
  ].filter(Boolean));
}

export function renderPanel(box, { state, selectedType, selectedResource }) {
  if (selectedResource) { renderResourcePanel(box, { state, resource: selectedResource }); return; }
  const meta = agentMeta(selectedType);
  const agent = state.agents[selectedType] || { status: "idle", tools: 0, recent: [], runs: 0 };
  const elapsed = agent.start ? fmtDuration((agent.status === "running" ? Date.now() / 1000 : (agent.end || agent.start)) - agent.start) : "";
  const stats = [`${agent.tools} thao tác`, elapsed, agent.tokens ? `${agent.tokens.toLocaleString("vi-VN")} token` : "", agent.runs > 1 ? `chạy ${agent.runs} lần` : ""].filter(Boolean).join(" · ");
  const recent = agent.recent.length
    ? el("div", { class: "recent mono" }, ...agent.recent.map((r) => el("div", {}, el("span", { class: "muted" }, clock(r.ts)), el("span", {}, shortToolName(r.tool)), el("span", { title: r.target }, r.target))))
    : el("div", { class: "empty" }, "Chưa có thao tác.");
  const report = agent.report ? el("pre", { class: "report mono" }, agent.report.slice(0, REPORT_PREVIEW_CHARS) + (agent.report.length > REPORT_PREVIEW_CHARS ? "\n… (xem đủ ở bảng 2D)" : "")) : null;

  // replaceChildren đổi null thành chữ "null", nên lọc các khối không có trước khi gắn
  box.replaceChildren(...[
    el("h2", {}, "Agent đang xem"),
    el("div", { class: "who" }, el("span", { class: "who-name", style: `--c:${meta.color}` }, el("i"), meta.label), el("span", { class: "badge " + agent.status }, STATUS_TEXT[agent.status])),
    el("div", { class: "stats" }, stats),
    el("div", {}, agent.now || ""),
    el("h2", {}, "Thao tác gần nhất"), recent,
    report && el("h2", {}, "Báo cáo đã nộp"), report,
    ...riskSection(state)].filter(Boolean));
}

// Khối rủi ro tự giải thích: cách tính điểm, ngưỡng mức độ, thiệt hại tối đa; bấm từng dòng xem kịch bản xấu nhất
function riskSection(state) {
  const findings = Object.values(state.findings).sort((a, b) => (b.score || 0) - (a.score || 0));
  const total = findings.reduce((sum, f) => sum + (f.financial_exposure_vnd || 0), 0);
  const help = el("div", { class: "risk-help" },
    "Mỗi dòng là một rủi ro các chuyên gia tìm thấy. ", el("b", {}, "Điểm"),
    " = Khả năng xảy ra (1–5) × Mức thiệt hại (1–5), cao nhất 25. Bấm vào dòng để xem kịch bản xấu nhất.",
    el("div", { class: "risk-legend" }, el("b", {}, "Mã rủi ro: "), DOMAIN_LEGEND, " (số phía sau là thứ tự trong báo cáo)"));
  const exposure = total ? el("div", { class: "risk-exposure" }, "Thiệt hại tối đa ước tính: ", el("b", {}, fmtVnd(total)),
    el("span", { class: "muted" }, " (cộng các rủi ro đã quy ra tiền)")) : null;
  const levels = el("div", { class: "levels" }, ...LEVELS.map((lv) =>
    el("span", { class: "level", style: `background:${lv.color}`, title: `Điểm ${lv.range}` },
      `${lv.name} (${lv.range}): ${findings.filter((f) => f.level === lv.name).length}`)));
  const items = findings.slice(0, PANEL_RISKS_SHOWN).map(riskItem);
  return [
    el("h2", {}, `Rủi ro phát hiện${findings.length ? " · " + findings.length : ""}`),
    state.verdict ? verdictBlock(state.verdict, "verdict") : null,
    help, exposure, levels,
    ...(items.length ? items : [el("div", { class: "empty" }, "Chưa có phát hiện nào.")]),
  ];
}

// Panel vẽ lại mỗi giây khi có agent đang chạy: nhớ dòng nào đang mở để không tự đóng lại
const openRiskIds = new Set();

function riskItem(f) {
  const color = LEVEL_COLOR[f.level] || "inherit";
  const formula = f.likelihood && f.impact ? `${f.likelihood}×${f.impact}` : "";
  const meta = [findingDomain(f), formula, f.level, f.financial_exposure_vnd ? `thiệt hại tối đa ${fmtVnd(f.financial_exposure_vnd)}` : "", `từ ${agentMeta(f.agent).label}`]
    .filter(Boolean).join(" · ");
  const item = el("details", { class: "risk-item", open: openRiskIds.has(f.id) },
    el("summary", {},
      el("span", { class: "risk-id", title: findingTooltip(f) }, el("b", { class: "mono" }, f.id), el("small", {}, findingDomain(f))),
      el("span", { class: "risk-title" }, f.title || "(chưa có tiêu đề)"),
      el("span", { class: "risk-score", style: `color:${color}`, title: "Điểm = Khả năng × Tác động" }, f.score ?? "–"),
      el("span", { class: "risk-meta" }, meta)),
    el("div", { class: "risk-detail" },
      el("div", {}, el("b", {}, "Kịch bản xấu nhất: "), f.worst_case || "agent chưa ghi."),
      el("div", {}, el("b", {}, "Bằng chứng: "), f.evidence || "agent chưa ghi.")));
  item.addEventListener("toggle", () => { if (item.open) openRiskIds.add(f.id); else openRiskIds.delete(f.id); });
  return item;
}

// Danh sách "ai gọi ai, theo thứ tự nào". Bấm một dòng để xem agent được gọi.
export function renderCalls(box, { state, activeTypes, onPick }) {
  const head = el("div", { class: "calls-head" }, el("b", {}, "Trình tự gọi agent"), el("span", { class: "muted" }, state.calls.length ? `${state.calls.length} lượt` : ""));
  if (!state.calls.length) {
    box.replaceChildren(head, el("div", { class: "calls-empty" },
      state.firstTs == null ? "Chưa có hoạt động trong phiên này." : "Chưa có agent nào được gọi. Main đang tự làm việc."));
    return;
  }
  const rows = state.calls.map((call) => {
    const from = agentMeta(call.from);
    const to = agentMeta(call.to);
    const duration = fmtDuration(((call.end || Date.now() / 1000) - call.start));
    const result = call.status === "running" ? "đang chạy"
      : call.verdict ? `✔ kết luận: ${verdictLabel(call.verdict)}` : call.findings ? `✔ ${call.findings} phát hiện` : "✔ xong";
    const row = el("button", { class: `call ${call.status}${activeTypes.has(call.to) ? " active" : ""}`, title: call.description },
      el("span", { class: "call-no", style: `--c:${to.color}` }, String(call.order)),
      el("span", { class: "call-body" },
        el("span", { class: "call-route" }, from.label, el("span", { class: "arrow" }, " → "), el("b", { style: `--c:${to.color}` }, to.label),
          call.parallel ? el("span", { class: "tag" }, "song song") : null),
        el("span", { class: "call-meta" }, `${clock(call.start)} · ${duration} · `, el("span", { class: "call-result" }, result))));
    row.onclick = () => onPick(call.to);
    return row;
  });
  box.replaceChildren(head, el("div", { class: "calls-list" }, ...rows));
}
