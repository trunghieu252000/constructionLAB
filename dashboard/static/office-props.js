// Đồ vật low-poly cho văn phòng 3D. Chỉ dựng hình; room-3d.js lo bố cục và trạng thái.
import * as THREE from "/static/three-module.js";
import { LEVELS } from "/static/live-common.js";

const COLORS = {
  wall: 0xf4f3ee, sofa: 0x6f8fa8, cushion: 0xe8b96a, paper: 0xffffff, trim: 0xcfd5d4, wood: 0xcfa77c, woodDark: 0x9c7b58, dark: 0x2f3b52,
  chair: 0x4a5160, skin: 0xf2d3b8, cabinet: 0x5d6b7a, stripe: 0x9fe3dd, glass: 0xb9dcf2, pot: 0xd9d4cc, leaf: 0x7fb069,
};
const HAIR = [0x3b2f2a, 0x2f2f35, 0x8a5a3c, 0x6b7280, 0x3b2f2a, 0xb08b5a];
export const SCREEN_COLOR = { idle: 0x46526a, running: 0x4d8dff, done: 0x35b874 };
const TABLE_Y = 1.5;
const PARTITION_HEIGHT = 1.2;
export const WALL_HEIGHT = 6.5;

const material = (color) => new THREE.MeshStandardMaterial({ color, roughness: 0.85 });

function add(parent, geometry, mat, [x, y, z]) {
  const mesh = new THREE.Mesh(geometry, mat);
  mesh.position.set(x, y, z);
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  parent.add(mesh);
  return mesh;
}
const box = (parent, size, color, position) => add(parent, new THREE.BoxGeometry(...size), material(color), position);

function place(scene, x, z, rotY = 0) {
  const group = new THREE.Group();
  group.position.set(x, 0, z);
  group.rotation.y = rotY;
  scene.add(group);
  return group;
}

// Sàn gỗ và tường sau kéo dài quá khung nhìn, để màn hình tỉ lệ nào cũng kín, không lộ nền trống
const ENDLESS = 240;

function woodFloorTexture() {
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = 512;
  const ctx = canvas.getContext("2d");
  const tones = ["#d9bf9c", "#d4b892", "#dec6a5", "#d1b48d"];
  for (let row = 0; row < 8; row++) {
    for (let col = -1; col < 2; col++) {
      ctx.fillStyle = tones[(row * 3 + col + 1) % tones.length];
      ctx.fillRect(col * 256 + (row % 2) * 128, row * 64, 255, 63);
    }
  }
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.wrapS = texture.wrapT = THREE.RepeatWrapping;
  texture.repeat.set(ENDLESS / 8, ENDLESS / 8);
  texture.anisotropy = 8;
  return texture;
}

export function buildShell(scene, { width, depth }, windows) {
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(ENDLESS, ENDLESS), new THREE.MeshStandardMaterial({ map: woodFloorTexture(), roughness: 0.8 }));
  floor.rotation.x = -Math.PI / 2;
  floor.receiveShadow = true;
  scene.add(floor);
  const back = -depth / 2;
  box(scene, [ENDLESS, 60, 0.4], COLORS.wall, [0, 30, back - 0.1]);
  box(scene, [ENDLESS, 0.35, 0.12], COLORS.trim, [0, 0.17, back + 0.14]);
  box(scene, [ENDLESS, 0.22, 0.2], COLORS.woodDark, [0, WALL_HEIGHT + 0.4, back + 0.16]);
  for (const side of [-1, 1]) buildPartition(scene, [side * width / 2, -depth / 2, side * width / 2, depth / 2]);
  for (const x of windows) {
    box(scene, [6.4, 3.4, 0.1], 0xffffff, [x, 4, back + 0.12]);
    for (const dx of [-1.5, 1.5]) box(scene, [2.8, 3, 0.1], COLORS.glass, [x + dx, 4, back + 0.18]).castShadow = false;
  }
}

// Sàn tô nhạt theo màu của vai, kèm tấm thảm dưới bàn
export function buildFloorZone(scene, [x1, z1, x2, z2], [deskX, deskZ], color) {
  const flat = (w, d, strength, x, y, z) => {
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, d), material(new THREE.Color(0xffffff).lerp(new THREE.Color(color), strength)));
    mesh.rotation.x = -Math.PI / 2;
    mesh.position.set(x, y, z);
    mesh.receiveShadow = true;
    scene.add(mesh);
  };
  flat(x2 - x1, z2 - z1, 0.14, (x1 + x2) / 2, 0.01, (z1 + z2) / 2);
  flat(5, 4.6, 0.32, deskX, 0.03, deskZ - 0.5);
}

export function buildPartition(scene, [x1, z1, x2, z2]) {
  const w = Math.abs(x2 - x1) || 0.25;
  const d = Math.abs(z2 - z1) || 0.25;
  const [x, z] = [(x1 + x2) / 2, (z1 + z2) / 2];
  box(scene, [w, PARTITION_HEIGHT, d], COLORS.wall, [x, PARTITION_HEIGHT / 2, z]);
  box(scene, [w + 0.06, 0.1, d + 0.06], COLORS.trim, [x, PARTITION_HEIGHT + 0.05, z]);
}

function buildChair(parent, x, z, rotY = 0) {
  const chair = place(parent, x, z, rotY);
  box(chair, [1, 0.15, 0.9], COLORS.chair, [0, 0.97, 0]);
  box(chair, [1, 1.1, 0.14], COLORS.chair, [0, 1.6, -0.5]);
  box(chair, [0.12, 0.9, 0.12], COLORS.chair, [0, 0.45, 0]);
}

// Màn hình quay ra phía người xem để thấy màu trạng thái, đặt lệch bên để không che nhân vật
export function buildDesk(scene, [x, z]) {
  const desk = place(scene, x, z);
  box(desk, [3.6, 0.14, 1.6], COLORS.wood, [0, TABLE_Y, 0]);
  for (const dx of [-1.65, 1.65]) box(desk, [0.14, TABLE_Y, 1.4], COLORS.woodDark, [dx, TABLE_Y / 2, 0]);
  buildChair(desk, -0.5, -1.4);
  const monitor = place(desk, 1, -0.1, -0.2);
  box(monitor, [0.5, 0.05, 0.4], COLORS.dark, [0, TABLE_Y + 0.1, 0]);
  box(monitor, [0.12, 0.4, 0.12], COLORS.dark, [0, TABLE_Y + 0.25, 0]);
  box(monitor, [1.35, 0.9, 0.09], COLORS.dark, [0, TABLE_Y + 0.85, 0]);
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.75), new THREE.MeshBasicMaterial({ color: SCREEN_COLOR.idle }));
  screen.position.set(0, TABLE_Y + 0.85, 0.05);
  monitor.add(screen);
  add(desk, new THREE.CylinderGeometry(0.13, 0.11, 0.3, 16), material(0xffffff), [-1.4, TABLE_Y + 0.22, 0.3]);
  box(desk, [0.7, 0.05, 0.9], 0xffffff, [-0.5, TABLE_Y + 0.1, 0.1]);
  return screen;
}

export function buildCharacter(scene, color, index) {
  const person = place(scene, 0, 0);
  add(person, new THREE.CapsuleGeometry(0.45, 0.6, 6, 16), material(color), [0, 1.75, 0]);
  add(person, new THREE.SphereGeometry(0.44, 24, 16), material(COLORS.skin), [0, 2.85, 0]);
  const hair = add(person, new THREE.SphereGeometry(0.47, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.52), material(HAIR[index % HAIR.length]), [0, 2.87, 0]);
  hair.rotation.x = -0.3;
  for (const side of [-0.15, 0.15]) add(person, new THREE.SphereGeometry(0.055, 10, 8), material(0x1f2328), [side, 2.87, 0.41]);
  return person;
}

// Bàn họp: 3 ghế phía xa và 2 ghế hai đầu. Trả về chỗ ngồi.
export function buildMeetingTable(scene, [x, z]) {
  box(scene, [6.4, 0.14, 2.6], COLORS.wood, [x, TABLE_Y, z]);
  for (const dx of [-2.4, 2.4]) box(scene, [0.3, TABLE_Y, 1.6], COLORS.woodDark, [x + dx, TABLE_Y / 2, z]);
  const seats = [[x - 2.1, z - 1.9, 0], [x, z - 1.9, 0], [x + 2.1, z - 1.9, 0], [x - 3.8, z, Math.PI / 2], [x + 3.8, z, -Math.PI / 2]];
  for (const seat of seats) buildChair(scene, ...seat);
  return seats;
}

export function buildCabinet(scene, [x, z]) {
  const cabinet = place(scene, x, z);
  box(cabinet, [2.2, 3.4, 1.2], COLORS.cabinet, [0, 1.7, 0]);
  for (let i = 0; i < 4; i++) box(cabinet, [1.4, 0.12, 0.05], COLORS.stripe, [0, 0.55 + i * 0.8, 0.62]);
}

export function buildPlant(scene, [x, z]) {
  const plant = place(scene, x, z);
  add(plant, new THREE.CylinderGeometry(0.45, 0.35, 0.8, 16), material(COLORS.pot), [0, 0.4, 0]);
  for (const [dx, y, dz, r] of [[0, 1.2, 0, 0.55], [0.3, 1.6, 0.1, 0.4], [-0.25, 1.55, -0.1, 0.42]]) {
    add(plant, new THREE.IcosahedronGeometry(r, 0), material(COLORS.leaf), [dx, y, dz]);
  }
}

// Ghế sofa kèm bàn trà phía trước
export function buildLounge(scene, [x, z, rotY = 0]) {
  const lounge = place(scene, x, z, rotY);
  box(lounge, [4.2, 0.7, 1.5], COLORS.sofa, [0, 0.5, 0]);
  box(lounge, [4.2, 1.1, 0.4], COLORS.sofa, [0, 1.1, -0.7]);
  for (const side of [-1, 1]) {
    box(lounge, [0.4, 0.95, 1.5], COLORS.sofa, [side * 2.1, 0.65, 0]);
    box(lounge, [0.7, 0.6, 0.25], COLORS.cushion, [side * 1.4, 1.15, -0.35]).rotation.x = -0.25;
  }
  box(lounge, [2.4, 0.12, 1.1], COLORS.wood, [0, 0.75, 2.1]);
  for (const side of [-1, 1]) box(lounge, [0.12, 0.7, 0.9], COLORS.woodDark, [side * 1, 0.35, 2.1]);
  box(lounge, [0.6, 0.08, 0.45], COLORS.paper, [0.4, 0.85, 2.1]);
}

const BOOK_COLORS = [0xb5524a, 0x3f6f9f, 0xd9a441, 0x5b8c5a, 0x7a5c99, 0xe4ddd0];
export function buildBookshelf(scene, [x, z, rotY = 0]) {
  const shelf = place(scene, x, z, rotY);
  box(shelf, [3.2, 3.4, 0.15], COLORS.woodDark, [0, 1.7, -0.45]);
  for (const side of [-1, 1]) box(shelf, [0.12, 3.4, 1], COLORS.wood, [side * 1.6, 1.7, 0]);
  for (let row = 0; row < 4; row++) {
    box(shelf, [3.2, 0.1, 1], COLORS.wood, [0, 0.1 + row * 1.08, 0]);
    if (row === 3) continue;
    for (let i = 0; i < 9; i++) {
      const height = 0.6 + ((i * 7 + row * 3) % 4) * 0.08;
      box(shelf, [0.24, height, 0.6], BOOK_COLORS[(i + row * 2) % BOOK_COLORS.length], [-1.3 + i * 0.29, 0.15 + row * 1.08 + height / 2, 0.05]);
    }
  }
}

export function buildPrinter(scene, [x, z, rotY = 0]) {
  const printer = place(scene, x, z, rotY);
  box(printer, [1.8, 1.2, 1.3], COLORS.trim, [0, 0.6, 0]);
  box(printer, [1.7, 0.7, 1.2], 0xf0f1f2, [0, 1.55, 0]);
  box(printer, [1.2, 0.08, 0.6], COLORS.dark, [0, 1.94, -0.1]);
  box(printer, [1, 0.05, 0.6], COLORS.paper, [0, 1.45, 0.8]);
}

export function buildWaterCooler(scene, [x, z]) {
  const cooler = place(scene, x, z);
  box(cooler, [0.9, 1.9, 0.9], 0xf0f1f2, [0, 0.95, 0]);
  box(cooler, [0.5, 0.3, 0.1], COLORS.dark, [0, 1.4, 0.46]);
  add(cooler, new THREE.CylinderGeometry(0.36, 0.36, 0.9, 20), material(COLORS.glass), [0, 2.35, 0]);
}

// Bảng trên tường sau: số rủi ro theo mức. Trả về hàm vẽ lại bảng.
export function buildRiskBoard(scene, { width, z }) {
  const height = 4.6;
  const canvas = document.createElement("canvas");
  canvas.width = 1400;
  canvas.height = Math.round(canvas.width * height / width);
  const ctx = canvas.getContext("2d");
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 8;
  box(scene, [width + 0.4, height + 0.4, 0.15], 0xb8bfc6, [0, 3.7, z + 0.15]);
  const face = new THREE.Mesh(new THREE.PlaneGeometry(width, height), new THREE.MeshBasicMaterial({ map: texture }));
  face.position.set(0, 3.7, z + 0.24);
  scene.add(face);
  return (findings) => {
    const { width: w, height: h } = canvas;
    const font = (size) => { ctx.font = `600 ${size}px -apple-system, "Segoe UI", Roboto, sans-serif`; };
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, w, h);
    ctx.textAlign = "center";
    ctx.fillStyle = "#1c2026";
    font(64);
    ctx.fillText("Bảng rủi ro", w / 2, h * 0.2);
    const gap = 24;
    const tile = (w - gap * (LEVELS.length + 1)) / LEVELS.length;
    LEVELS.forEach((level, i) => {
      const x = gap + i * (tile + gap);
      ctx.fillStyle = level.color;
      ctx.fillRect(x, h * 0.3, tile, h * 0.62);
      ctx.fillStyle = "#ffffff";
      font(140);
      ctx.fillText(String(findings.filter((f) => f.level === level.name).length), x + tile / 2, h * 0.68);
      font(42);
      ctx.fillText(level.name.charAt(0) + level.name.slice(1).toLowerCase(), x + tile / 2, h * 0.84);
    });
    texture.needsUpdate = true;
  };
}
