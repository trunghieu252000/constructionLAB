// Đồ vật low-poly cho văn phòng 3D: phòng, bàn làm việc, nhân vật, tủ hồ sơ, tủ server, bảng trắng.
// Chỉ dựng hình, không biết gì về sự kiện agent. room-3d.js lo phần trạng thái & hiệu ứng.
import * as THREE from "three";

export const PALETTE = {
  background: 0xe9edf0, floor: 0xdfe5e6, wall: 0xf3f4f1, wallTrim: 0xd5dad9,
  wood: 0xc9a47c, woodDark: 0x9c7b58, monitorBody: 0x2f3b52, screenIdle: 0x263248,
  chair: 0x4a5160, skin: 0xf2d3b8, mug: 0xffffff, cabinet: 0x5d6b7a, cabinetStripe: 0x9fe3dd,
  rack: 0x2c3340, board: 0xffffff, boardFrame: 0xb8bfc6, plantPot: 0xd9d4cc, plantLeaf: 0x7fb069,
};
const HAIR_COLORS = [0xe8e8e8, 0x6b7280, 0x3b2f2a, 0x8a5a3c, 0x2f2f35, 0xc9b08a];

export const DESK = { width: 3.2, depth: 1.6, height: 1.5 };
const SEAT_HEIGHT = 1.05;
const SCREEN_SIZE = { width: 1.45, height: 0.9 };

function mat(color, extra = {}) {
  return new THREE.MeshStandardMaterial({ color, roughness: 0.85, metalness: 0, ...extra });
}

function box(w, h, d, material, x = 0, y = 0, z = 0) {
  const mesh = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), material);
  mesh.position.set(x, y, z);
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  return mesh;
}

// ---- Phòng: sàn, tường sau cao (treo bảng), tường hai bên thấp ----
export function buildRoom(scene, { width, depth }) {
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(width, depth), mat(PALETTE.floor));
  floor.rotation.x = -Math.PI / 2;
  floor.receiveShadow = true;
  scene.add(floor);
  const wallMat = mat(PALETTE.wall);
  const trimMat = mat(PALETTE.wallTrim);
  const backZ = -depth / 2;
  scene.add(box(width, 7, 0.4, wallMat, 0, 3.5, backZ));
  scene.add(box(width, 0.3, 0.5, trimMat, 0, 0.15, backZ + 0.05));
  for (const side of [-1, 1]) {
    scene.add(box(0.4, 1.3, depth, wallMat, side * width / 2, 0.65, 0));
    scene.add(box(0.5, 0.12, depth, trimMat, side * width / 2, 1.36, 0));
  }
}

// ---- Bàn làm việc + màn hình + bàn phím + cốc + ghế ----
export function buildDesk(position) {
  const group = new THREE.Group();
  group.position.copy(position);
  const wood = mat(PALETTE.wood);
  const woodDark = mat(PALETTE.woodDark);
  group.add(box(DESK.width, 0.12, DESK.depth, wood, 0, DESK.height, 0));
  for (const [x, z] of [[-1.45, -0.65], [1.45, -0.65], [-1.45, 0.65], [1.45, 0.65]]) {
    group.add(box(0.1, DESK.height, 0.1, woodDark, x, DESK.height / 2, z));
  }
  const monitorMat = mat(PALETTE.monitorBody, { roughness: 0.5 });
  group.add(box(0.18, 0.3, 0.18, monitorMat, 0, DESK.height + 0.2, -0.35));
  const monitorY = DESK.height + 0.35 + SCREEN_SIZE.height / 2;
  group.add(box(SCREEN_SIZE.width + 0.1, SCREEN_SIZE.height + 0.1, 0.08, monitorMat, 0, monitorY, -0.35));
  // Màn hình quay về phía nhân vật (-z). Camera nhìn thấy mặt sau, nên thêm dải đèn trên đỉnh để thấy trạng thái.
  const screenMat = new THREE.MeshStandardMaterial({ color: PALETTE.screenIdle, emissive: PALETTE.screenIdle, emissiveIntensity: 0.4 });
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(SCREEN_SIZE.width, SCREEN_SIZE.height), screenMat);
  screen.position.set(0, monitorY, -0.4);
  screen.rotation.y = Math.PI;
  group.add(screen);
  const ledMat = new THREE.MeshStandardMaterial({ color: 0x3a4152, emissive: 0x000000 });
  group.add(box(SCREEN_SIZE.width * 0.6, 0.05, 0.05, ledMat, 0, monitorY + SCREEN_SIZE.height / 2 + 0.08, -0.33));
  group.add(box(1.1, 0.05, 0.35, mat(0x3d4452), 0, DESK.height + 0.08, -0.6));
  const mug = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.11, 0.3, 16), mat(PALETTE.mug));
  mug.position.set(1.15, DESK.height + 0.21, 0.1);
  mug.castShadow = true;
  group.add(mug);
  const chairMat = mat(PALETTE.chair);
  group.add(box(1.0, 0.15, 0.9, chairMat, 0, SEAT_HEIGHT - 0.08, -1.45));
  group.add(box(1.0, 1.1, 0.14, chairMat, 0, SEAT_HEIGHT + 0.55, -1.95));
  group.add(box(0.12, SEAT_HEIGHT - 0.15, 0.12, chairMat, 0, (SEAT_HEIGHT - 0.15) / 2, -1.45));
  const screenLight = new THREE.PointLight(0xffffff, 0, 4, 2);
  screenLight.position.set(0, monitorY, -0.9);
  group.add(screenLight);
  return { group, screenMat, ledMat, screenLight, top: new THREE.Vector3(position.x, DESK.height + 0.3, position.z + 0.2) };
}

// ---- Nhân vật: thân con nhộng màu áo, đầu tròn, tóc nửa cầu, mắt chấm ----
export function buildCharacter(position, { shirtColor, index }) {
  const group = new THREE.Group();
  group.position.set(position.x, 0, position.z - 1.4);
  const shirt = mat(shirtColor);
  const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.42, 0.5, 6, 16), shirt);
  body.position.y = SEAT_HEIGHT + 0.67;
  body.castShadow = true;
  const head = new THREE.Group();
  head.position.y = SEAT_HEIGHT + 1.72;
  const face = new THREE.Mesh(new THREE.SphereGeometry(0.42, 24, 16), mat(PALETTE.skin));
  face.castShadow = true;
  const hair = new THREE.Mesh(new THREE.SphereGeometry(0.445, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.52), mat(HAIR_COLORS[index % HAIR_COLORS.length]));
  hair.rotation.x = -0.25;
  hair.castShadow = true;
  const eyeMat = new THREE.MeshBasicMaterial({ color: 0x1f2328 });
  const eyes = [-0.14, 0.14].map((x) => {
    const eye = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), eyeMat);
    eye.position.set(x, 0.02, 0.38);
    return eye;
  });
  head.add(face, hair, ...eyes);
  group.add(body, head);
  return { group, body, head, bodyBaseY: body.position.y, headBaseY: head.position.y };
}

// ---- Tủ hồ sơ (điểm đến của Read/Grep/Bash...) ----
export function buildCabinet(position) {
  const group = new THREE.Group();
  group.position.copy(position);
  const bodyMat = mat(PALETTE.cabinet, { roughness: 0.6 });
  group.add(box(2.4, 4.2, 1.4, bodyMat, 0, 2.1, 0));
  const stripeMat = new THREE.MeshStandardMaterial({ color: PALETTE.cabinetStripe, emissive: PALETTE.cabinetStripe, emissiveIntensity: 0.15 });
  for (let i = 0; i < 4; i++) group.add(box(1.6, 0.12, 0.05, stripeMat, 0, 0.7 + i * 0.95, 0.72));
  return { group, stripeMat, flash: 0 };
}

// ---- Tủ server (điểm đến của WebFetch/WebSearch) ----
export function buildServerRack(position) {
  const group = new THREE.Group();
  group.position.copy(position);
  group.add(box(2.0, 4.6, 1.4, mat(PALETTE.rack, { roughness: 0.5 }), 0, 2.3, 0));
  const leds = [];
  for (let row = 0; row < 7; row++) {
    for (let col = 0; col < 3; col++) {
      const ledMat = new THREE.MeshStandardMaterial({ color: 0x1b5e3a, emissive: 0x3ddc84, emissiveIntensity: 0.3 });
      group.add(box(0.12, 0.08, 0.04, ledMat, -0.5 + col * 0.25, 0.7 + row * 0.55, 0.72));
      leds.push(ledMat);
    }
  }
  return { group, leds, flash: 0 };
}

// ---- Bảng trắng rủi ro trên tường sau ----
export function buildWhiteboard(position, { width, height }) {
  const group = new THREE.Group();
  group.position.copy(position);
  const frameMat = mat(PALETTE.boardFrame, { roughness: 0.5 });
  group.add(box(width + 0.3, height + 0.3, 0.12, frameMat, 0, 0, 0));
  group.add(box(width, height, 0.14, mat(PALETTE.board, { roughness: 0.4 }), 0, 0, 0.02));
  group.add(box(width * 0.9, 0.12, 0.35, frameMat, 0, -height / 2 - 0.15, 0.2));
  return { group, frameMat };
}

export function buildPlant(position) {
  const group = new THREE.Group();
  group.position.copy(position);
  const pot = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.35, 0.8, 16), mat(PALETTE.plantPot));
  pot.position.y = 0.4;
  pot.castShadow = true;
  group.add(pot);
  const leafMat = mat(PALETTE.plantLeaf);
  for (const [x, y, z, r] of [[0, 1.2, 0, 0.55], [0.3, 1.6, 0.1, 0.4], [-0.25, 1.55, -0.1, 0.42]]) {
    const leaf = new THREE.Mesh(new THREE.IcosahedronGeometry(r, 0), leafMat);
    leaf.position.set(x, y, z);
    leaf.castShadow = true;
    group.add(leaf);
  }
  return group;
}

// ---- Phòng ban: vách ngăn thấp (đã chừa khoảng cửa), sàn tô nhạt theo màu phòng ----
const PARTITION = { height: 1.2, thickness: 0.25 };

export function buildPartitions(scene, segments) {
  const wallMat = mat(PALETTE.wall);
  const trimMat = mat(PALETTE.wallTrim);
  for (const [x1, z1, x2, z2] of segments) {
    const length = Math.hypot(x2 - x1, z2 - z1);
    const alongX = Math.abs(x2 - x1) > Math.abs(z2 - z1);
    const [w, d] = alongX ? [length, PARTITION.thickness] : [PARTITION.thickness, length];
    scene.add(box(w, PARTITION.height, d, wallMat, (x1 + x2) / 2, PARTITION.height / 2, (z1 + z2) / 2));
    scene.add(box(w + 0.05, 0.08, d + 0.05, trimMat, (x1 + x2) / 2, PARTITION.height + 0.04, (z1 + z2) / 2));
  }
}

export function buildFloorZone(scene, [x1, z1, x2, z2], color) {
  const tint = new THREE.Color(0xffffff).lerp(new THREE.Color(color), 0.14);
  const zone = new THREE.Mesh(new THREE.PlaneGeometry(x2 - x1, z2 - z1), mat(tint));
  zone.rotation.x = -Math.PI / 2;
  zone.position.set((x1 + x2) / 2, 0.01, (z1 + z2) / 2);
  zone.receiveShadow = true;
  scene.add(zone);
}

// ---- Bàn họp phòng Điều hành: 3 ghế phía xa (quay về camera) + 2 ghế hai đầu ----
export function buildMeetingTable(scene, center) {
  const tableWidth = 6.4;
  const tableDepth = 2.6;
  const wood = mat(PALETTE.wood);
  const woodDark = mat(PALETTE.woodDark);
  scene.add(box(tableWidth, 0.12, tableDepth, wood, center.x, DESK.height, center.z));
  for (const [dx, dz] of [[-2.9, -1.1], [2.9, -1.1], [-2.9, 1.1], [2.9, 1.1]]) {
    scene.add(box(0.12, DESK.height, 0.12, woodDark, center.x + dx, DESK.height / 2, center.z + dz));
  }
  const farZ = center.z - tableDepth / 2 - 0.55;
  const endX = tableWidth / 2 + 0.55;
  const spots = [
    { pos: new THREE.Vector3(center.x - 2.1, 0, farZ), rotY: 0 },
    { pos: new THREE.Vector3(center.x, 0, farZ), rotY: 0 },
    { pos: new THREE.Vector3(center.x + 2.1, 0, farZ), rotY: 0 },
    { pos: new THREE.Vector3(center.x - endX, 0, center.z), rotY: Math.PI / 2 },
    { pos: new THREE.Vector3(center.x + endX, 0, center.z), rotY: -Math.PI / 2 },
  ];
  const chairMat = mat(PALETTE.chair);
  for (const spot of spots) {
    const chair = new THREE.Group();
    chair.position.copy(spot.pos);
    chair.rotation.y = spot.rotY;
    chair.add(box(0.9, 0.15, 0.9, chairMat, 0, SEAT_HEIGHT - 0.08, 0));
    chair.add(box(0.9, 1.0, 0.14, chairMat, 0, SEAT_HEIGHT + 0.5, -0.5));
    chair.add(box(0.12, SEAT_HEIGHT - 0.15, 0.12, chairMat, 0, (SEAT_HEIGHT - 0.15) / 2, 0));
    scene.add(chair);
  }
  return spots;
}
