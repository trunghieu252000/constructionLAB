// Văn phòng Hội đồng 3D, chỉ để xem. Mỗi vai một phòng; xong việc thì đi sang bàn họp ở phòng Điều phối.
// Trạng thái suy ra ở live-common.js (dùng chung với trang bảng), đồ vật ở office-props.js.
import * as THREE from "/static/three-module.js";
import { AGENTS, STAGES, agentMeta, el, startLiveSession, freshState, applyEvent, verdictLabel } from "/static/live-common.js";
import {
  SCREEN_COLOR, WALL_HEIGHT, buildShell, buildFloorZone, buildPartition, buildDesk, buildCharacter,
  buildMeetingTable, buildCabinet, buildPlant, buildRiskBoard, buildLounge, buildBookshelf, buildPrinter, buildWaterCooler,
} from "/static/office-props.js";

// ---- Hai bố cục: ngang cho máy tính, dọc cho điện thoại / cửa sổ hẹp ----
// rect = [x1, z1, x2, z2]; path = các điểm phải đi qua từ bàn, ra cửa phòng, tới gần bàn họp.
const LANDSCAPE = {
  room: { width: 40, depth: 27 }, pitch: 50, windows: [-50, -38, -26, -13.5, 13.5, 26, 38, 50], boardWidth: 13,
  rooms: {
    "legal-advisor":    { rect: [-20, -13.5, -6.7, -2.5], desk: [-13.3, -7.5], path: [[-10.4, -8.9], [-8.5, -2.5]] },
    "construction-qc":  { rect: [-6.7, -13.5, 6.7, -2.5], desk: [0, -7.5], path: [[2.9, -8.9], [3.4, -2.5], [3.4, 5.5]] },
    "finance-cfo":      { rect: [6.7, -13.5, 20, -2.5], desk: [13.3, -7.5], path: [[10.4, -8.9], [8.5, -2.5]] },
    "project-director": { rect: [-20, -2.5, -10, 13.5], desk: [-15, 5], path: [[-10, 3.6]] },
    "main":             { rect: [-10, -2.5, 10, 13.5], desk: [0, 2.2] },
    "excel-assistant":  { rect: [10, -2.5, 20, 13.5], desk: [15, 5], path: [[10, 3.6]] },
  },
  partitions: [
    [-20, -2.5, -9.7, -2.5], [-7.3, -2.5, 2.2, -2.5], [4.6, -2.5, 7.3, -2.5], [9.7, -2.5, 20, -2.5],
    [-6.7, -13.5, -6.7, -2.5], [6.7, -13.5, 6.7, -2.5],
    [-10, -2.5, -10, 2.4], [-10, 4.8, -10, 13.5], [10, -2.5, 10, 2.4], [10, 4.8, 10, 13.5],
  ],
  table: [0, 9.5], cabinets: [[-18.4, -12.6], [18.4, -12.6], [-5.2, -1.7]],
  plants: [[-8.8, 12.3], [8.8, 12.3], [-11.2, 12.3], [11.2, 12.3], [-5.6, -12.3], [5.6, -12.3], [-22, -12.3], [22, -12.3], [-32, -12.3], [32, -12.3]],
  lounges: [[-15.5, 9.6], [-27, -11.5], [27, -11.5]],
  bookshelves: [[-18, -1.6], [18, -1.6], [-9, -12.7], [9, -12.7], [-38, -12.6], [38, -12.6]],
  printers: [[18, 10.5, -Math.PI / 2]], coolers: [[6, -1.7], [-23, -4], [23, -4]],
};
const PORTRAIT = {
  room: { width: 24, depth: 38 }, pitch: 56, windows: [-29, -18, 18, 29], boardWidth: 18,
  rooms: {
    "legal-advisor":    { rect: [-12, -19, -4, -8], desk: [-8, -13], path: [[-5.3, -14.4], [-5.3, -8]] },
    "construction-qc":  { rect: [-4, -19, 4, -8], desk: [0, -13], path: [[2.7, -14.4], [2.7, -8], [3.2, 0.5]] },
    "finance-cfo":      { rect: [4, -19, 12, -8], desk: [8, -13], path: [[5.3, -14.4], [5.3, -8]] },
    "main":             { rect: [-12, -8, 12, 7], desk: [0, -4] },
    "project-director": { rect: [-12, 7, 0, 19], desk: [-6, 13], path: [[-6.5, 7]] },
    "excel-assistant":  { rect: [0, 7, 12, 19], desk: [6, 13], path: [[5.5, 7]] },
  },
  partitions: [
    [-12, -8, -6.5, -8], [-4.1, -8, 1.5, -8], [3.9, -8, 4.1, -8], [6.5, -8, 12, -8],
    [-4, -19, -4, -8], [4, -19, 4, -8],
    [-12, 7, -7.7, 7], [-5.3, 7, 4.3, 7], [6.7, 7, 12, 7], [0, 7, 0, 19],
  ],
  table: [0, 4.8], cabinets: [[-10.4, -7.1]],
  plants: [[-10.8, 5.6], [10.8, 5.6], [-10.8, 17.8], [10.8, 17.8], [-14, -17.8], [14, -17.8]],
  lounges: [[-8.4, -0.6, Math.PI / 2], [8.4, -0.6, -Math.PI / 2]],
  bookshelves: [[-10, 8.1], [10, 8.1]], printers: [[1.5, 17.2, Math.PI / 2]], coolers: [[10.8, -7]],
};
const STATUS_TEXT = { idle: "chờ", running: "đang làm", done: "xong" };
const DESK_SEAT = [-0.5, -1.4]; // ghế so với tâm bàn
const WALK_SPEED = 5;
const LIVE_WINDOW_S = 6;        // sự kiện cũ hơn là lịch sử: đặt luôn vào chỗ, không diễn cảnh đi
const FIT_MARGIN = 0.96;

const container = document.getElementById("scene");
const calm = window.matchMedia("(prefers-reduced-motion: reduce)");
const camera = new THREE.PerspectiveCamera(30, 1, 1, 400);
let state = freshState();
let office = null; // cảnh đang hiển thị, dựng lại khi đổi giữa bố cục ngang và dọc

const statusOf = (type) => (state.agents[type] || {}).status || "idle";

// ---- Dựng cảnh ----
function buildOffice(layout) {
  const scene = new THREE.Scene();
  scene.add(new THREE.HemisphereLight(0xffffff, 0xb5b0a5, 1.9));
  const sun = new THREE.DirectionalLight(0xfff3e0, 2);
  sun.position.set(12, 30, 18);
  sun.castShadow = true;
  sun.shadow.mapSize.set(4096, 4096);
  Object.assign(sun.shadow.camera, { left: -42, right: 42, top: 32, bottom: -32, near: 1, far: 100 });
  sun.shadow.bias = -0.0005;
  sun.shadow.normalBias = 0.04;
  scene.add(sun);

  const { width, depth } = layout.room;
  buildShell(scene, layout.room, layout.windows);
  layout.partitions.forEach((segment) => buildPartition(scene, segment));
  layout.cabinets.forEach((position) => buildCabinet(scene, position));
  layout.plants.forEach((position) => buildPlant(scene, position));
  layout.lounges.forEach((position) => buildLounge(scene, position));
  layout.bookshelves.forEach((position) => buildBookshelf(scene, position));
  layout.printers.forEach((position) => buildPrinter(scene, position));
  layout.coolers.forEach((position) => buildWaterCooler(scene, position));
  const drawBoard = buildRiskBoard(scene, { width: layout.boardWidth, z: -depth / 2 });
  const chairs = buildMeetingTable(scene, layout.table);

  const seats = Object.entries(layout.rooms).map(([type, room]) => {
    const [x, z] = room.desk;
    const { color, label } = agentMeta(type);
    buildFloorZone(scene, room.rect, room.desk, color);
    const statusNode = el("span");
    const tag = el("div", { class: "tag idle", style: `--c:${color}` }, el("b", {}, label), statusNode);
    container.append(tag);
    return {
      type, tag, statusNode, screen: buildDesk(scene, room.desk), person: buildCharacter(scene, color, Object.keys(AGENTS).indexOf(type)),
      home: [x + DESK_SEAT[0], z + DESK_SEAT[1], 0], path: room.path, chair: null, atTable: false, route: [],
      tagPoint: new THREE.Vector3(x, 0.4, z + 1.7),
    };
  });
  const corners = [-1, 1].flatMap((side) => [[0, depth / 2], [0, -depth / 2], [WALL_HEIGHT, -depth / 2]]
    .map(([y, z]) => new THREE.Vector3(side * (width / 2 + 0.3), y, z)));
  return { layout, scene, sun, seats, chairs, corners, drawBoard };
}

function disposeOffice({ scene, sun, seats }) {
  seats.forEach((seat) => seat.tag.remove());
  scene.traverse((node) => {
    if (!node.isMesh) return;
    node.geometry.dispose();
    node.material.map?.dispose();
    node.material.dispose();
  });
  sun.dispose();
}

// ---- Đi sang bàn họp khi xong, về lại phòng khi được gọi lại ----
function sendTo(seat, atTable, animate) {
  if (atTable && !seat.chair) seat.chair = office.chairs.find((chair) => !office.seats.some((s) => s.chair === chair));
  const end = atTable ? seat.chair : seat.home;
  if (!atTable) seat.chair = null;
  seat.atTable = atTable;
  if (animate && !calm.matches) {
    seat.route = [...(atTable ? seat.path : [...seat.path].reverse()), end];
    return;
  }
  seat.route = [];
  seat.person.position.set(end[0], 0, end[1]);
  seat.person.rotation.y = end[2];
}

function walk(seat, dt, now) {
  const [x, z, facing] = seat.route[0];
  const { position, rotation } = seat.person;
  const [dx, dz] = [x - position.x, z - position.z];
  const distance = Math.hypot(dx, dz);
  const step = WALK_SPEED * dt;
  position.y = Math.abs(Math.sin(now / 90)) * 0.15;
  if (distance > step) {
    position.x += dx / distance * step;
    position.z += dz / distance * step;
    rotation.y = Math.atan2(dx, dz);
    return;
  }
  position.x = x;
  position.z = z;
  seat.route.shift();
  if (!seat.route.length) {
    position.y = 0;
    rotation.y = facing;
  }
}

// ---- Đưa trạng thái lên cảnh ----
function stepText() {
  if (state.verdict) return `Kết luận: ${verdictLabel(state.verdict)}`;
  const running = state.stages.lastIndexOf("running");
  const stage = running >= 0 ? running : state.stages.lastIndexOf("done");
  return stage >= 0 ? `Bước ${stage + 1}/${STAGES.length}: ${STAGES[stage].name}` : "";
}

function sync(animate) {
  const findings = Object.values(state.findings);
  for (const seat of office.seats) {
    const status = statusOf(seat.type);
    const count = findings.filter((f) => f.agent === seat.type).length;
    seat.tag.className = "tag " + status;
    seat.statusNode.textContent = STATUS_TEXT[status] + (count ? ` · ${count} rủi ro` : "");
    seat.screen.material.color.set(SCREEN_COLOR[status]);
    const atTable = Boolean(seat.path) && status === "done";
    if (atTable !== seat.atTable) sendTo(seat, atTable, animate);
  }
  office.drawBoard(findings);
  document.getElementById("step").textContent = stepText();
}

// ---- Responsive: chọn bố cục theo tỉ lệ khung, rồi lùi camera vừa đủ để thấy cả văn phòng ----
function frameExtent(distance, direction) {
  camera.position.copy(direction).multiplyScalar(distance);
  camera.lookAt(0, 0, 0);
  camera.updateMatrixWorld();
  const points = office.corners.map((corner) => corner.clone().project(camera));
  const [xs, ys] = [points.map((p) => p.x), points.map((p) => p.y)];
  return { width: Math.max(...xs) - Math.min(...xs), height: Math.max(...ys) - Math.min(...ys), middleY: (Math.max(...ys) + Math.min(...ys)) / 2 };
}

function fitCamera(width, height) {
  camera.clearViewOffset();
  camera.aspect = width / height;
  camera.updateProjectionMatrix();
  const pitch = THREE.MathUtils.degToRad(office.layout.pitch);
  const direction = new THREE.Vector3(0, Math.sin(pitch), Math.cos(pitch));
  let [near, far] = [30, 300];
  for (let i = 0; i < 24; i++) {
    const middle = (near + far) / 2;
    const extent = frameExtent(middle, direction);
    if (extent.width <= 2 * FIT_MARGIN && extent.height <= 2 * FIT_MARGIN) far = middle;
    else near = middle;
  }
  const { middleY } = frameExtent(far, direction);
  camera.setViewOffset(width, height, 0, -middleY * height / 2, width, height);
}

function start() {
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  container.append(renderer.domElement);

  function resize() {
    const { clientWidth: width, clientHeight: height } = container;
    if (!width || !height) return;
    const layout = width < height ? PORTRAIT : LANDSCAPE;
    if (!office || office.layout !== layout) {
      if (office) disposeOffice(office);
      office = buildOffice(layout);
      office.seats.forEach((seat) => sendTo(seat, false, false));
      sync(false);
    }
    renderer.setSize(width, height);
    fitCamera(width, height);
    for (const seat of office.seats) {
      const point = seat.tagPoint.clone().project(camera);
      seat.tag.style.transform = `translate(${(point.x + 1) / 2 * width}px, ${(1 - point.y) / 2 * height}px) translate(-50%, -50%)`;
    }
    renderer.render(office.scene, camera);
  }
  resize();
  new ResizeObserver(resize).observe(container);

  let last = performance.now();
  renderer.setAnimationLoop((now) => {
    if (!office) return;
    const dt = Math.min(Math.max(now - last, 0) / 1000, 0.1);
    last = now;
    for (const seat of office.seats) {
      if (seat.route.length) walk(seat, dt, now);
      else seat.person.position.y = statusOf(seat.type) === "running" && !calm.matches ? Math.abs(Math.sin(now / 250)) * 0.1 : 0;
    }
    renderer.render(office.scene, camera);
  });

  startLiveSession({
    selectEl: document.getElementById("session"),
    onReset: () => { state = freshState(); if (office) sync(false); },
    onEvent: (ev) => { applyEvent(state, ev); if (office) sync(Date.now() / 1000 - ev.ts < LIVE_WINDOW_S); },
    onStatus: (live, text) => { document.getElementById("status").textContent = text; },
  });
}

try {
  start();
} catch (error) {
  console.error(error);
  container.replaceChildren(el("p", { id: "error" }, "Trình duyệt này không hiển thị được 3D. Hãy dùng trang dạng bảng."));
}
