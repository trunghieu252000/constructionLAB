// Văn phòng Hội đồng 3D, xem theo từng bước pipeline. Camera lia tới bước đang diễn ra, bàn không
// liên quan mờ đi. Chỉ 2 cảnh bay: giao việc (tờ giấy) và nộp báo cáo (tập hồ sơ); thao tác của agent
// hiện bằng bộ đếm trên bảng tên. State ở live-common.js, đồ vật ở office-props.js, giao diện ở office-hud.js.
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { CSS2DRenderer, CSS2DObject } from "three/addons/renderers/CSS2DRenderer.js";
import {
  STAGES, LEVELS, VERDICT_COLORS, AGENT_TOOLS, agentMeta, el, startLiveSession,
  freshState, applyEvent, currentStage, stateAtStage, verdictLabel, DOMAIN_LEGEND, findingDomain, resourceKind,
} from "/static/live-common.js";
import {
  PALETTE, buildRoom, buildDesk, buildCharacter, buildCabinet, buildServerRack, buildWhiteboard, buildPlant,
  buildPartitions, buildFloorZone, buildMeetingTable,
} from "/static/office-props.js";
import { STAGE_GUIDE, RESOURCE_INFO, renderPipeline, renderStepCard, renderPanel, renderCalls } from "/static/office-hud.js";

// ---- Bố cục văn phòng ----
const ROOM = { width: 40, depth: 30 };
// Mỗi agent một phòng ban. rect = [x1, z1, x2, z2]; desk = tâm bàn; door = khe cửa sang phòng Điều hành.
// Hàng sau: nhóm thẩm định song song ở bước [2]. Hàng trước: Chủ tịch HĐ, Điều hành (Main), Thư ký.
const DEPARTMENTS = {
  "legal-advisor":    { name: "Phòng Pháp lý",     rect: [-20, -15, -6.67, -3], desk: [-13.3, -9], door: [-7.8, -3], label: [-13.3, -4.2] },
  "construction-qc":  { name: "Phòng Kỹ thuật",    rect: [-6.67, -15, 6.67, -3], desk: [0, -9], door: [0, -3], label: [3.6, -4.2] },
  "finance-cfo":      { name: "Phòng Tài chính",   rect: [6.67, -15, 20, -3], desk: [13.3, -9], door: [7.8, -3], label: [13.3, -4.2] },
  "project-director": { name: "Phòng Chủ tịch HĐ", rect: [-20, -3, -9, 15], desk: [-14.5, 4], door: [-9, 5], label: [-14.5, 13.8] },
  "main":             { name: "Phòng Điều hành",   rect: [-9, -3, 9, 15], desk: [0, 1], label: [-5, 13.8] },
  "excel-assistant":  { name: "Phòng Thư ký",      rect: [9, -3, 20, 15], desk: [14.5, 4], door: [9, 5], label: [14.5, 13.8] },
};
const DESK_POSITIONS = Object.fromEntries(Object.entries(DEPARTMENTS).map(([type, dept]) => [type, dept.desk]));
// Vách ngăn, đã chừa cửa rộng 2.2 tại các vị trí door ở trên
const PARTITION_SEGMENTS = [
  [-20, -3, -8.9, -3], [-6.7, -3, -1.1, -3], [1.1, -3, 6.7, -3], [8.9, -3, 20, -3],
  [-6.67, -15, -6.67, -3], [6.67, -15, 6.67, -3],
  [-9, -3, -9, 3.9], [-9, 6.1, -9, 15], [9, -3, 9, 3.9], [9, 6.1, 9, 15],
];
const MEETING_CENTER = new THREE.Vector3(0, 0, 8.5);
const EXTRA_DESK_POSITIONS = [[-14.5, 11.5], [14.5, 11.5], [-14.5, -13], [14.5, -13]];
// Tủ dùng chung đặt trong phòng Điều hành, hai bên bàn Main, tránh lối đi từ các cửa tới bàn họp
const CABINET_POS = new THREE.Vector3(-7.3, 0, 1);
const RACK_POS = new THREE.Vector3(7.4, 0, 1);
const BOARD = { center: new THREE.Vector3(0, 4.6, -14.65), width: 14, height: 4.6 };
const WALK_SPEED = 5;           // đơn vị/giây khi agent xong việc đi sang phòng Điều hành
const SIDE_STEP = 2.6;          // bước ra khỏi bàn trước khi đi tới cửa
const NOTE = { size: 1.0, gap: 1.2, columns: 11 };
const BUBBLE_Y = 3.75;
const NAME_TAG_Y = 0.95;
const OVERVIEW_CAMERA = { pos: new THREE.Vector3(0, 31, 24), target: new THREE.Vector3(0, 2, -8) }; // đủ thấy cả bảng rủi ro ở tường sau
const MIDDLE_SEAT_BUBBLE_LIFT = 0.9; // ghế giữa bàn họp: bong bóng cao hơn để không đè 2 ghế bên cạnh

// ---- Nhịp hiệu ứng ----
const LIVE_WINDOW_S = 6;        // sự kiện cũ hơn => lịch sử: cập nhật ngay, không bay hiệu ứng
const REPLAY_MAX_GAP_MS = 1200; // khi phát lại, khoảng nghỉ giữa 2 sự kiện tối đa
const REPLAY_START_DELAY_MS = 400;
const HANDOFF_FLIGHT_S = 1.6;
const TOOL_FLASH = 0.5;         // thao tác chỉ làm tủ hồ sơ / tủ server sáng nhẹ, không bay giấy
const DIM_OPACITY = 0.22;
const CAMERA_EASE = 2.2;
const MIN_CAMERA_SPREAD = 6;    // bước chỉ có 1 người: vẫn lùi đủ xa để thấy bối cảnh xung quanh
const BUBBLE_MAX_CHARS = 30;

const DONE_COLOR = new THREE.Color(0x23955a);
const IDLE_SCREEN = new THREE.Color(PALETTE.screenIdle);
const LED_OFF = new THREE.Color(0x000000);
const LEVEL_COLOR = Object.fromEntries(LEVELS.map((l) => [l.name, l.color]));

// ---- Renderer, camera, ánh sáng ----
const container = document.getElementById("scene");
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.toneMapping = THREE.NeutralToneMapping;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap; // PCFSoftShadowMap đã bị xoá trong r187
container.append(renderer.domElement);

const labelRenderer = new CSS2DRenderer();
Object.assign(labelRenderer.domElement.style, { position: "absolute", top: "0", left: "0", pointerEvents: "none" });
container.append(labelRenderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(PALETTE.background);
scene.fog = new THREE.Fog(PALETTE.background, 50, 95);

const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 200);
camera.position.copy(OVERVIEW_CAMERA.pos);
const controls = new OrbitControls(camera, renderer.domElement);
controls.target.copy(OVERVIEW_CAMERA.target);
controls.enableDamping = true;
controls.maxPolarAngle = Math.PI * 0.47;
controls.minDistance = 8;
controls.maxDistance = 60;

scene.add(new THREE.HemisphereLight(0xffffff, 0xb0b8bf, 1.3));
const sun = new THREE.DirectionalLight(0xffffff, 1.7);
sun.position.set(10, 22, 14);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -28, right: 28, top: 28, bottom: -28, near: 1, far: 70 });
sun.shadow.bias = -0.0005;
scene.add(sun);

function makeLabel(className, position, ...children) {
  const node = el("div", { class: className }, ...children);
  const label = new CSS2DObject(node);
  label.position.copy(position);
  scene.add(label);
  return node;
}

// ---- Dựng văn phòng ----
buildRoom(scene, ROOM);
for (const [type, dept] of Object.entries(DEPARTMENTS)) {
  buildFloorZone(scene, dept.rect, agentMeta(type).color);
  makeLabel("room-label", new THREE.Vector3(dept.label[0], 0.05, dept.label[1]), dept.name);
}
buildPartitions(scene, PARTITION_SEGMENTS);
const meetingSpots = buildMeetingTable(scene, MEETING_CENTER);
const cabinet = buildCabinet(CABINET_POS);
const rack = buildServerRack(RACK_POS);
const board = buildWhiteboard(BOARD.center, BOARD);
scene.add(cabinet.group, rack.group, board.group, buildPlant(new THREE.Vector3(-7.8, 0, 14)), buildPlant(new THREE.Vector3(7.8, 0, 14)));
// Nhãn tủ có bộ đếm và bấm được: mở danh sách file / trang web các agent đã động tới
const resourcePlaces = {
  files: { group: cabinet.group, label: makeLabel("place-label clickable", new THREE.Vector3(CABINET_POS.x, 4.8, CABINET_POS.z)) },
  web: { group: rack.group, label: makeLabel("place-label clickable", new THREE.Vector3(RACK_POS.x, 5.2, RACK_POS.z)) },
};
for (const [resource, place] of Object.entries(resourcePlaces)) {
  place.group.traverse((child) => { child.userData.resource = resource; });
  place.label.onclick = () => selectResource(resource);
}

function refreshResourceLabels() {
  for (const [resource, place] of Object.entries(resourcePlaces)) {
    const info = RESOURCE_INFO[resource];
    place.label.replaceChildren(info.title + " · ", el("b", {}, String(state.resources[resource].count)), " " + info.unit);
    place.label.classList.toggle("selected", selectedResource === resource);
  }
}
makeLabel("board-title", new THREE.Vector3(BOARD.center.x, BOARD.center.y + BOARD.height / 2 - 0.35, BOARD.center.z + 0.2), "Bảng rủi ro", el("div", { class: "board-legend" }, DOMAIN_LEGEND));
const verdictNode = makeLabel("verdict-label", new THREE.Vector3(BOARD.center.x, BOARD.center.y + BOARD.height / 2 + 0.9, BOARD.center.z + 0.3));

// ---- Chỗ ngồi của từng agent: bàn + nhân vật + bảng tên + bong bóng ----
const seats = new Map();
let extraSeatCount = 0;

function collectMaterials(group) {
  const materials = new Set();
  group.traverse((child) => {
    if (child.isMesh) materials.add(child.material);
    child.userData.agentType = group.userData.agentType;
  });
  materials.forEach((m) => { m.transparent = true; }); // để làm mờ bàn không thuộc bước đang xem
  return [...materials];
}

function createSeat(type) {
  const meta = agentMeta(type);
  const [x, z] = DESK_POSITIONS[type] || EXTRA_DESK_POSITIONS[extraSeatCount++ % EXTRA_DESK_POSITIONS.length];
  const position = new THREE.Vector3(x, 0, z);
  const desk = buildDesk(position);
  const character = buildCharacter(position, { shirtColor: new THREE.Color(meta.color), index: seats.size });
  desk.group.userData.agentType = type;
  character.group.userData.agentType = type;
  scene.add(desk.group, character.group);

  const bubble = el("div", { class: "bubble" }); // gắn vào nhân vật để đi theo khi sang phòng Điều hành
  const bubbleLabel = new CSS2DObject(bubble);
  bubbleLabel.position.set(0, BUBBLE_Y, 0);
  character.group.add(bubbleLabel);
  const count = el("span", { class: "count" });
  const nameTag = makeLabel("name-tag", new THREE.Vector3(x, NAME_TAG_Y, z + 0.85), el("i"), meta.label, count);
  nameTag.style.setProperty("--c", meta.color);

  const door = DEPARTMENTS[type] && DEPARTMENTS[type].door;
  const seat = {
    type, desk, character, bubble, nameTag, count, color: new THREE.Color(meta.color), pulse: 0, dim: 1, charDim: 1,
    deskMaterials: collectMaterials(desk.group), characterMaterials: collectMaterials(character.group), anchor: desk.top,
    home: { pos: character.group.position.clone(), rotY: 0 }, door: door ? new THREE.Vector3(door[0], 0, door[1]) : null,
    spot: "desk", meetingIndex: null, walk: null, bubbleLabel,
  };
  seats.set(type, seat);
  return seat;
}

const seatFor = (type) => seats.get(type) || createSeat(type);
Object.keys(DESK_POSITIONS).forEach(seatFor);

// ---- Xong việc thì đi sang bàn họp phòng Điều hành; được gọi lại thì đi về phòng ban ----
let nextMeetingIndex = 0;

function meetingSpotFor(seat) {
  if (seat.meetingIndex == null) seat.meetingIndex = nextMeetingIndex++;
  return meetingSpots[seat.meetingIndex % meetingSpots.length];
}

function desiredSpot(seat) {
  if (!seat.door) return "desk"; // Main và agent ngoài pipeline ngồi yên một chỗ
  return (state.agents[seat.type] || {}).status === "done" ? "meeting" : "desk";
}

function walkPath(seat, toMeeting, target) {
  const home = seat.home.pos;
  const side = new THREE.Vector3(home.x + SIDE_STEP * (Math.sign(seat.door.x - home.x) || 1), 0, home.z);
  const here = seat.character.group.position.clone().setY(0);
  return toMeeting ? [here, side, seat.door, target] : [here, seat.door, side, home];
}

function placeSeat(seat, animate) {
  const spot = desiredSpot(seat);
  if (spot === seat.spot) return;
  seat.spot = spot;
  const target = spot === "meeting" ? meetingSpotFor(seat) : seat.home;
  const group = seat.character.group;
  const isMiddleSeat = spot === "meeting" && seat.meetingIndex % meetingSpots.length === 1;
  seat.bubbleLabel.position.y = BUBBLE_Y + (isMiddleSeat ? MIDDLE_SEAT_BUBBLE_LIFT : 0);
  if (!animate) {
    seat.walk = null;
    group.position.copy(target.pos);
    group.rotation.y = target.rotY;
    return;
  }
  seat.walk = { points: walkPath(seat, spot === "meeting", target.pos), seg: 0, finalRotY: target.rotY };
}

const syncPositions = (animate) => seats.forEach((seat) => placeSeat(seat, animate));

// Đặt lại mọi người ngay lập tức; ai xong trước ngồi ghế họp trước
function placeAllInstantly() {
  nextMeetingIndex = 0;
  const endOf = (seat) => (state.agents[seat.type] || {}).end || 0;
  const ordered = [...seats.values()].sort((a, b) => endOf(a) - endOf(b));
  ordered.forEach((seat) => { seat.spot = null; seat.meetingIndex = null; });
  ordered.forEach((seat) => placeSeat(seat, false));
}

function updateWalkers(dt, elapsed) {
  for (const seat of seats.values()) {
    if (!seat.walk) continue;
    const group = seat.character.group;
    let budget = WALK_SPEED * dt;
    while (budget > 0 && seat.walk) {
      const next = seat.walk.points[seat.walk.seg + 1];
      if (!next) {
        group.rotation.y = seat.walk.finalRotY;
        group.position.y = 0;
        seat.walk = null;
        break;
      }
      const dx = next.x - group.position.x;
      const dz = next.z - group.position.z;
      const dist = Math.hypot(dx, dz);
      if (dist <= budget) {
        group.position.x = next.x;
        group.position.z = next.z;
        budget -= dist;
        seat.walk.seg += 1;
      } else {
        group.position.x += (dx / dist) * budget;
        group.position.z += (dz / dist) * budget;
        group.rotation.y = Math.atan2(dx, dz); // nhân vật quay mặt theo hướng đi
        budget = 0;
      }
    }
    if (seat.walk) group.position.y = Math.abs(Math.sin(elapsed * 12)) * 0.15;
  }
}

// ---- Cảnh bay: chỉ giao việc và nộp báo cáo ----
const FLIGHT_SHAPES = { doc: new THREE.BoxGeometry(0.55, 0.04, 0.75), folder: new THREE.BoxGeometry(0.65, 0.14, 0.85) };
const flightMaterials = new Map();
function flightMaterial(color) {
  const key = new THREE.Color(color).getHex();
  if (!flightMaterials.has(key)) flightMaterials.set(key, new THREE.MeshStandardMaterial({ color: key, roughness: 0.7 }));
  return flightMaterials.get(key);
}

let flights = [];
function launch(from, to, { shape, color, onArrive }) {
  const mesh = new THREE.Mesh(FLIGHT_SHAPES[shape], flightMaterial(color));
  mesh.castShadow = true;
  mesh.position.copy(from);
  const control = from.clone().lerp(to, 0.5);
  control.y += 2 + from.distanceTo(to) * 0.15;
  scene.add(mesh);
  flights.push({ mesh, curve: new THREE.QuadraticBezierCurve3(from.clone(), control, to.clone()), t: 0, onArrive });
}

function updateFlights(dt) {
  for (let i = flights.length - 1; i >= 0; i--) {
    const flight = flights[i];
    flight.t = Math.min(1, flight.t + dt / HANDOFF_FLIGHT_S);
    const eased = flight.t < 0.5 ? 2 * flight.t * flight.t : 1 - Math.pow(-2 * flight.t + 2, 2) / 2;
    flight.mesh.position.copy(flight.curve.getPoint(eased));
    flight.mesh.rotation.y += dt * 3;
    flight.mesh.rotation.z = Math.sin(flight.t * Math.PI) * 0.4;
    if (flight.t < 1) continue;
    scene.remove(flight.mesh);
    flights.splice(i, 1);
    flight.onArrive?.();
  }
}

function clearFlights() {
  flights.forEach((flight) => scene.remove(flight.mesh));
  flights = [];
}

// ---- Đường nối "ai gọi ai": giữ lại suốt phiên, đánh số theo thứ tự gọi ----
const CALL_LINK_Y = 2.1;
const callLinks = new Map();

function buildCallLink(call) {
  const color = new THREE.Color(agentMeta(call.to).color);
  const from = seatFor(call.from).anchor.clone().setY(CALL_LINK_Y);
  const to = seatFor(call.to).anchor.clone().setY(CALL_LINK_Y);
  const samePair = [...callLinks.values()].filter((l) => l.from === call.from && l.to === call.to).length;
  const control = from.clone().lerp(to, 0.5);
  control.y += 3 + from.distanceTo(to) * 0.12 + samePair * 0.8; // gọi lại cùng agent: vòng cung cao hơn để không chồng
  const curve = new THREE.QuadraticBezierCurve3(from, control, to);
  const material = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0.9 });
  const mesh = new THREE.Mesh(new THREE.TubeGeometry(curve, 48, 0.06, 6, false), material);
  const badge = el("div", { class: "call-badge", style: `--c:${agentMeta(call.to).color}` }, String(call.order));
  const label = new CSS2DObject(badge);
  label.position.copy(curve.getPoint(0.5));
  mesh.add(label);
  scene.add(mesh);
  return { mesh, material, badge, label, from: call.from, to: call.to, running: true };
}

function syncCallLinks() {
  for (const call of state.calls) {
    const link = callLinks.get(call.id) || callLinks.set(call.id, buildCallLink(call)).get(call.id);
    link.running = call.status === "running";
    link.badge.classList.toggle("done", !link.running);
  }
}

function updateCallLinks(elapsed) {
  for (const link of callLinks.values()) {
    link.material.opacity = link.running ? 0.65 + 0.3 * Math.sin(elapsed * 5) : 0.35;
  }
}

function clearCallLinks() {
  for (const link of callLinks.values()) {
    link.mesh.remove(link.label);
    link.badge.remove();
    scene.remove(link.mesh);
    link.mesh.geometry.dispose();
    link.material.dispose();
  }
  callLinks.clear();
}

// ---- Giấy note rủi ro trên bảng trắng ----
const notes = new Map();
const noteGeometry = new THREE.BoxGeometry(NOTE.size, NOTE.size, 0.04);

function noteSlot(index) {
  const col = index % NOTE.columns;
  const row = Math.floor(index / NOTE.columns);
  const left = BOARD.center.x - ((NOTE.columns - 1) * NOTE.gap) / 2;
  // hàng đầu nằm dưới tiêu đề + dòng chú thích mã; bảng cao 4.6 chứa vừa 3 hàng note
  return new THREE.Vector3(left + col * NOTE.gap, BOARD.center.y + 0.6 - row * NOTE.gap, BOARD.center.z + 0.14);
}

function syncNotes(spawnFrom) {
  for (const finding of Object.values(state.findings)) {
    const color = new THREE.Color(LEVEL_COLOR[finding.level] || "#9aa1ab");
    let note = notes.get(finding.id);
    if (!note) {
      const mesh = new THREE.Mesh(noteGeometry, new THREE.MeshStandardMaterial({ color, roughness: 0.9 }));
      mesh.rotation.z = (Math.random() - 0.5) * 0.16;
      mesh.position.copy(spawnFrom || noteSlot(notes.size));
      scene.add(mesh);
      const label = new CSS2DObject(el("div", { class: "note-label" }, finding.id, el("small", {}, findingDomain(finding))));
      mesh.add(label);
      note = { mesh, label };
      notes.set(finding.id, note);
    }
    note.score = finding.score || 0;
    note.severe = finding.level === LEVELS[0].name;
    note.mesh.material.color.copy(color);
  }
}

function updateNotes(dt, elapsed) {
  const ordered = [...notes.values()].sort((a, b) => b.score - a.score);
  const follow = 1 - Math.exp(-dt * 5);
  ordered.forEach((note, i) => {
    note.mesh.position.lerp(noteSlot(i), follow);
    note.mesh.scale.setScalar(note.severe ? 1 + 0.06 * Math.sin(elapsed * 5) : 1);
  });
}

function clearNotes() {
  for (const note of notes.values()) {
    note.mesh.remove(note.label);
    note.label.element.remove();
    scene.remove(note.mesh);
    note.mesh.material.dispose();
  }
  notes.clear();
}

function syncVerdict() {
  verdictNode.textContent = state.verdict ? "Kết luận: " + verdictLabel(state.verdict).toUpperCase() : "";
  verdictNode.style.color = VERDICT_COLORS[state.verdict] || "";
  board.frameMat.color.set(state.verdict ? VERDICT_COLORS[state.verdict] : PALETTE.boardFrame);
}

// ---- Xem theo bước: bước đang xem, ai được làm nổi, camera ----
let liveState = freshState();
let state = liveState;           // state đang hiển thị: liveState, hoặc ảnh chụp cuối một bước khi xem lại
let isLive = true;
let reviewStage = 0;
let isOverview = false;
let focusStage = -1;
let cameraGoal = null;

const viewedStage = () => (isLive ? currentStage(state) : reviewStage);

// Agent ngoài pipeline (vd Explore) đang chạy cũng được làm nổi khi theo dõi live
function focusTypes(stage) {
  const extras = isLive ? Object.keys(state.agents).filter((t) => !DESK_POSITIONS[t] && state.agents[t].status === "running") : [];
  return [...STAGE_GUIDE[stage].focus, ...extras];
}

function stageCameraGoal(stage) {
  const points = focusTypes(stage).map((t) => seatFor(t).anchor);
  if (focusTypes(stage).includes("main")) points.push(MEETING_CENTER.clone().setY(1.8));
  const center = points.reduce((sum, p) => sum.add(p), new THREE.Vector3()).divideScalar(points.length);
  const spread = Math.max(MIN_CAMERA_SPREAD, ...points.map((p) => p.distanceTo(center)));
  const target = new THREE.Vector3(center.x, 1.8, center.z);
  return { target, pos: target.clone().add(new THREE.Vector3(0, 8 + spread * 0.75, 10 + spread * 1.0)) };
}

function refreshFocus(force = false) {
  const stage = viewedStage();
  if (stage === focusStage && !force) return;
  if (stage !== focusStage) { selectedType = focusTypes(stage)[0]; selectedResource = null; } // panel đi theo người chính của bước
  focusStage = stage;
  cameraGoal = isOverview ? OVERVIEW_CAMERA : stageCameraGoal(stage);
}

controls.addEventListener("start", () => { cameraGoal = null; }); // người dùng tự xoay thì thôi lia camera

function updateCamera(dt) {
  if (!cameraGoal) return;
  const follow = 1 - Math.exp(-dt * CAMERA_EASE);
  camera.position.lerp(cameraGoal.pos, follow);
  controls.target.lerp(cameraGoal.target, follow);
  if (camera.position.distanceTo(cameraGoal.pos) < 0.05) cameraGoal = null;
}

// ---- Nhân vật, màn hình, bong bóng theo trạng thái ----
function updateSeats(dt, elapsed) {
  const showAll = isOverview || state.firstTs == null; // chưa có sự kiện: không làm mờ ai
  const focused = new Set(showAll ? seats.keys() : focusTypes(Math.max(focusStage, 0)));
  const follow = 1 - Math.exp(-dt * 4);
  for (const seat of seats.values()) {
    const status = (state.agents[seat.type] || {}).status || "idle";
    const { body, head, group, bodyBaseY, headBaseY } = seat.character;
    const typing = status === "running" && seat.spot === "desk" ? Math.abs(Math.sin(elapsed * 12 + seat.anchor.x)) * 0.035 : 0;
    seat.pulse = Math.max(0, seat.pulse - dt * 1.5);
    if (!seat.walk) group.position.y = seat.pulse * (1 - seat.pulse) * 1.8; // nhảy lên khi nhận việc
    body.position.y = bodyBaseY + typing;
    head.position.y = headBaseY + typing;
    head.rotation.x = status === "running" ? 0.08 + Math.sin(elapsed * 3) * 0.05 : status === "done" ? -0.15 : 0;
    head.rotation.z = status === "done" ? Math.sin(elapsed * 1.5 + seat.anchor.x) * 0.06 : 0;

    const { screenMat, ledMat, screenLight } = seat.desk;
    const screenColor = status === "running" ? seat.color : status === "done" ? DONE_COLOR : IDLE_SCREEN;
    screenMat.color.copy(screenColor);
    screenMat.emissive.copy(screenColor);
    screenMat.emissiveIntensity = status === "running" ? 0.9 + 0.2 * Math.sin(elapsed * 20) : 0.4;
    screenLight.color.copy(screenColor);
    ledMat.emissive.copy(status === "idle" ? LED_OFF : screenColor);
    ledMat.emissiveIntensity = status === "running" ? 1.5 : 0.8;

    const deskTarget = focused.has(seat.type) ? 1 : DIM_OPACITY;
    const charTarget = seat.spot === "meeting" || seat.walk ? 1 : deskTarget; // đã sang bàn họp: luôn rõ
    seat.dim += (deskTarget - seat.dim) * follow;
    seat.charDim += (charTarget - seat.charDim) * follow;
    seat.deskMaterials.forEach((m) => { m.opacity = seat.dim; });
    seat.characterMaterials.forEach((m) => { m.opacity = seat.charDim; });
    screenLight.intensity = status === "running" ? 6 * seat.dim : 0;
    const labelOpacity = (dim) => String(0.3 + 0.7 * (dim - DIM_OPACITY) / (1 - DIM_OPACITY));
    seat.nameTag.style.opacity = labelOpacity(seat.dim);
    seat.bubble.style.opacity = labelOpacity(seat.charDim);
  }
  cabinet.flash = Math.max(0, cabinet.flash - dt * 1.5);
  cabinet.stripeMat.emissiveIntensity = 0.15 + cabinet.flash * 1.4;
  rack.flash = Math.max(0, rack.flash - dt * 1.5);
  rack.leds.forEach((led, i) => { led.emissiveIntensity = 0.3 + (rack.flash > 0 ? Math.max(0, Math.sin(elapsed * 25 + i * 1.7)) * 1.5 * rack.flash : 0); });
}

function bubbleText(type) {
  const agent = state.agents[type];
  if (!agent || agent.status === "idle") return "";
  if (agent.status === "done") {
    if (type === "main") return "✔ Đã trả lời";
    const findings = Object.values(state.findings).filter((f) => f.agent === type).length;
    const result = type === "project-director" && state.verdict ? verdictLabel(state.verdict) : findings ? `${findings} phát hiện` : "";
    return `✔ ${agentMeta(type).label}${result ? " · " + result : ""}`;
  }
  const now = agent.now || "Đang làm…";
  return "💻 " + (now.length > BUBBLE_MAX_CHARS ? now.slice(0, BUBBLE_MAX_CHARS) + "…" : now);
}

function refreshSeatLabels() {
  for (const seat of seats.values()) {
    const text = bubbleText(seat.type);
    seat.bubble.textContent = text; // bong bóng rỗng tự ẩn bằng CSS :empty (CSS2DRenderer ghi đè style.display mỗi frame)
    seat.bubble.classList.toggle("done", text.startsWith("✔"));
    const tools = (state.agents[seat.type] || {}).tools || 0;
    seat.count.textContent = tools ? `📄 ${tools}` : "";
    seat.nameTag.classList.toggle("selected", seat.type === selectedType);
  }
}

// ---- Hiệu ứng theo sự kiện (chỉ khi theo dõi live) ----
function animateEvent(ev) {
  if (ev.event === "PreToolUse" && AGENT_TOOLS.includes(ev.tool_name)) {
    const target = seatFor(ev.target);
    launch(seatFor(ev.agent_type).anchor, target.anchor, { shape: "doc", color: 0xffffff, onArrive: () => { target.pulse = 1; } });
  } else if (ev.event === "PreToolUse" && resourceKind(ev)) {
    const place = resourceKind(ev) === "web" ? rack : cabinet;
    place.flash = Math.max(place.flash, TOOL_FLASH);
  } else if (ev.event === "SubagentStart") {
    seatFor(ev.agent_type).pulse = 1;
  } else if (ev.event === "SubagentStop") {
    const main = seatFor("main");
    launch(seatFor(ev.agent_type).anchor, main.anchor, {
      shape: "folder", color: agentMeta(ev.agent_type).color,
      onArrive: () => { main.pulse = 1; syncNotes(main.anchor); syncVerdict(); },
    });
  }
}

// ---- Giao diện phủ ----
let selectedType = "main";
let selectedResource = null; // "files" | "web" khi đang xem tủ, null khi đang xem một agent

function selectAgent(type) { selectedType = type; selectedResource = null; queueRender(); }
function selectResource(resource) { selectedResource = resource; queueRender(); }
const hud = {
  pipeline: document.getElementById("pipeline"), step: document.getElementById("step"),
  panel: document.getElementById("panel"), calls: document.getElementById("calls"),
};

let renderQueued = false;
function queueRender() {
  if (renderQueued) return;
  renderQueued = true;
  requestAnimationFrame(() => {
    renderQueued = false;
    const stage = viewedStage();
    const reached = currentStage(liveState);
    renderPipeline(hud.pipeline, { stages: state.stages, reached, focusStage: stage, onPick: goToStage });
    renderStepCard(hud.step, {
      state, stage, reached, isLive, isOverview, focusTypes: focusTypes(stage),
      onPrev: () => goToStage(stage - 1), onNext: () => goToStage(stage + 1), onPick: goToStage,
      onLive: followLive, onOverview: toggleOverview,
    });
    renderPanel(hud.panel, { state, selectedType, selectedResource });
    renderCalls(hud.calls, { state, activeTypes: new Set(focusTypes(stage)), onPick: selectAgent });
    refreshSeatLabels();
    refreshResourceLabels();
  });
}

// Vẽ lại toàn bộ cảnh từ `state` hiện tại (không hiệu ứng), dùng khi đổi bước hoặc quay lại live
function redrawFromState() {
  clearFlights();
  clearNotes();
  clearCallLinks();
  syncNotes(null);
  syncVerdict();
  syncCallLinks();
  placeAllInstantly();
  refreshFocus(true);
  queueRender();
}

// ---- Áp sự kiện: live, lịch sử, phát lại, xem lại từng bước ----
let sessionEvents = [];
let replayTimers = [];

function apply(ev, animate) {
  applyEvent(liveState, ev);
  if (!isLive) { queueRender(); return; } // đang xem lại: chỉ cập nhật chip "đã tới bước nào"
  if (animate) animateEvent(ev);
  else { syncNotes(null); syncVerdict(); }
  syncCallLinks();
  syncPositions(animate);
  refreshFocus();
  queueRender();
}

function stopReplay() {
  if (!replayTimers.length) return;
  replayTimers.forEach(clearTimeout);
  replayTimers = [];
  liveState = freshState();
  sessionEvents.forEach((ev) => applyEvent(liveState, ev));
  document.getElementById("replay").disabled = false;
}

function goToStage(stage) {
  stopReplay();
  const reached = currentStage(liveState);
  if (stage < 0 || stage > reached) return;
  isLive = false;
  reviewStage = stage;
  state = stateAtStage(sessionEvents, stage);
  redrawFromState();
}

function followLive() {
  isLive = true;
  state = liveState;
  redrawFromState();
}

function toggleOverview() {
  isOverview = !isOverview;
  refreshFocus(true);
  queueRender();
}

function resetScene() {
  replayTimers.forEach(clearTimeout);
  replayTimers = [];
  liveState = freshState();
  state = liveState;
  isLive = true;
  focusStage = -1;
  clearFlights();
  clearNotes();
  clearCallLinks();
  syncVerdict();
  placeAllInstantly();
  queueRender();
}

function replay() {
  const snapshot = sessionEvents.slice();
  if (!snapshot.length) return;
  resetScene();
  const button = document.getElementById("replay");
  button.disabled = true;
  let at = REPLAY_START_DELAY_MS;
  snapshot.forEach((ev, i) => {
    if (i > 0) at += Math.min(Math.max(0, (ev.ts - snapshot[i - 1].ts) * 1000), REPLAY_MAX_GAP_MS);
    replayTimers.push(setTimeout(() => apply(ev, true), at));
  });
  // Sự kiện live đến trong lúc phát lại được áp nốt khi phát lại xong
  replayTimers.push(setTimeout(() => {
    sessionEvents.slice(snapshot.length).forEach((ev) => apply(ev, false));
    replayTimers = [];
    button.disabled = false;
  }, at + HANDOFF_FLIGHT_S * 1000));
}

document.getElementById("replay").onclick = replay;

// ---- Chọn agent bằng chuột (bỏ qua khi đang kéo xoay) ----
const raycaster = new THREE.Raycaster();
const pointer = new THREE.Vector2();
let pointerDownAt = null;
renderer.domElement.addEventListener("pointerdown", (e) => { pointerDownAt = [e.clientX, e.clientY]; });
renderer.domElement.addEventListener("pointerup", (e) => {
  if (!pointerDownAt || Math.hypot(e.clientX - pointerDownAt[0], e.clientY - pointerDownAt[1]) > 5) return;
  const rect = renderer.domElement.getBoundingClientRect();
  pointer.set(((e.clientX - rect.left) / rect.width) * 2 - 1, -((e.clientY - rect.top) / rect.height) * 2 + 1);
  raycaster.setFromCamera(pointer, camera);
  const hit = raycaster.intersectObjects(scene.children, true).find((h) => h.object.userData.agentType || h.object.userData.resource);
  if (!hit) return;
  if (hit.object.userData.resource) selectResource(hit.object.userData.resource);
  else selectAgent(hit.object.userData.agentType);
});

// ---- Vòng lặp vẽ ----
// Thẻ hai bên và thẻ bước phía dưới che một phần màn hình: dịch tâm khung nhìn vào vùng còn trống
const BOTTOM_CARD_SHIFT_PX = 180;
function resize() {
  const { clientWidth: w, clientHeight: h } = container;
  renderer.setSize(w, h);
  labelRenderer.setSize(w, h);
  camera.aspect = w / h;
  const shift = (hud.panel.offsetWidth + 24) - (hud.calls.offsetWidth + 24); // >0: dịch sang trái, <0: sang phải
  camera.setViewOffset(w + Math.abs(shift), h + BOTTOM_CARD_SHIFT_PX, Math.max(shift, 0), BOTTOM_CARD_SHIFT_PX, w, h);
  camera.updateProjectionMatrix();
}
window.addEventListener("resize", resize);
resize();

const timer = new THREE.Timer();
renderer.setAnimationLoop((now) => {
  timer.update(now);
  const dt = Math.min(timer.getDelta(), 0.1);
  const elapsed = timer.getElapsed();
  updateFlights(dt);
  updateNotes(dt, elapsed);
  updateCallLinks(elapsed);
  updateWalkers(dt, elapsed);
  updateSeats(dt, elapsed);
  updateCamera(dt);
  controls.update();
  renderer.render(scene, camera);
  labelRenderer.render(scene, camera);
});
setInterval(() => { if (isLive && Object.values(state.agents).some((a) => a.status === "running")) queueRender(); }, 1000);

startLiveSession({
  selectEl: document.getElementById("session"),
  onReset: () => { sessionEvents = []; resetScene(); },
  onEvent: (ev) => {
    sessionEvents.push(ev);
    if (replayTimers.length) return; // đang phát lại: sẽ áp khi phát lại xong
    apply(ev, Date.now() / 1000 - ev.ts < LIVE_WINDOW_S);
  },
  onStatus: (live, text) => {
    document.getElementById("dot").className = "dot" + (live ? " live" : "");
    document.getElementById("statusText").textContent = text;
  },
});
window.__room3dReady = true;
