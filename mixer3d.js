// 3D mixers for the mobile live view. Models are the Polaris mixer app's own FBX files.
import * as THREE from 'three';
import { FBXLoader } from 'three/addons/loaders/FBXLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const BLADE = { 1: 'mixer_1_blade1', 2: 'mixer_2_blade' };
const WATER = { 1: 'mixer_1_water', 2: 'mixer_2_water' };
const cache = {};
const load = v => cache[v] || (cache[v] = new FBXLoader().loadAsync(`models/mixer${v}.fbx`));
let live = [];

function dispose() {
  live.forEach(m => { cancelAnimationFrame(m.raf); m.renderer.dispose(); m.renderer.forceContextLoss(); m.renderer.domElement.remove(); });
  live = [];
}

async function mountOne(el) {
  const variant = +el.dataset.variant, level = +el.dataset.level, spin = el.dataset.spin === '1';
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); }
  catch (e) { el.textContent = '3D view is not available on this device'; return; }
  const w = el.clientWidth || 300, h = el.clientHeight || 300;
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.setSize(w, h);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 2.2;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  const sun = new THREE.DirectionalLight(0xffffff, 1.4); sun.position.set(3, 5, 4); scene.add(sun);
  scene.add(new THREE.HemisphereLight(0xcfe0ff, 0x1a2340, 2));
  const camera = new THREE.PerspectiveCamera(35, w / h, 0.1, 100);
  const rec = { renderer, raf: 0 }; live.push(rec); el.appendChild(renderer.domElement);

  const object = (await load(variant)).clone(true);
  if (!el.isConnected) return;
  object.scale.setScalar(0.01);
  const box = new THREE.Box3().setFromObject(object), size = box.getSize(new THREE.Vector3()), mid = box.getCenter(new THREE.Vector3());
  object.position.sub(mid);
  scene.add(object);
  const fit = Math.max(size.y, size.x / camera.aspect) / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
  camera.position.set(0, size.y * 0.08, fit * 1.12 + size.z / 2);
  camera.lookAt(0, 0, 0);

  // stirrer spins around its own centre
  let pivot = null;
  const blade = object.getObjectByName(BLADE[variant]);
  if (blade && blade.geometry) {
    object.updateMatrixWorld(true);
    blade.geometry.computeBoundingBox();
    const c = blade.localToWorld(blade.geometry.boundingBox.getCenter(new THREE.Vector3()));
    const parent = blade.parent;
    pivot = new THREE.Group(); pivot.position.copy(parent.worldToLocal(c));
    parent.add(pivot); pivot.attach(blade);
  }
  // liquid: our own cylinder inside the tank, so the level reads clearly
  const water = object.getObjectByName(WATER[variant]);
  let liquid = null, target = level / 100, cur = level / 100 * 0.35, bottom = 0, full = 0;
  if (water) {
    object.updateMatrixWorld(true);
    const wb = new THREE.Box3().setFromObject(water), ws = wb.getSize(new THREE.Vector3()), wc = wb.getCenter(new THREE.Vector3());
    water.visible = false;
    bottom = wb.min.y + size.y * 0.025;
    full = size.y * (variant === 1 ? 0.56 : 0.54);
    liquid = new THREE.Mesh(new THREE.CylinderGeometry(ws.x * 0.47, ws.x * 0.47, 1, 40), new THREE.MeshBasicMaterial({ color: 0x1f7aff, transparent: true, opacity: 0.8, toneMapped: false }));
    liquid.position.set(wc.x, bottom, wc.z);
    liquid.visible = level > 0;
    scene.add(liquid);
  }
  let last = performance.now();
  (function frame(now = last) {
    const dt = Math.min((now - last) / 1000, 0.4); last = now;
    if (pivot && spin) pivot.rotation.y += dt * 3;
    if (liquid) {
      cur += (target - cur) * Math.min(1, dt * 2.5);
      liquid.scale.y = full * cur;
      liquid.position.y = bottom + (full * cur) / 2;
    }
    renderer.render(scene, camera);
    rec.raf = requestAnimationFrame(frame);
  })();
}

window.mountMixers = () => { dispose(); document.querySelectorAll('.m3d').forEach(mountOne); };
window.disposeMixers = dispose;
if (document.querySelector('.m3d')) window.mountMixers();
