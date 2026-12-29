// The 3D stage: the robot or the component of a page in the place of its picture, to turn and to move. site.js loads this file on the page of a
// robot when its picture is in view and the page is idle, and on that of a component when somebody asks for it. The models are made by
// tools/pictures/make_3d.py and make_parts.py. When something fails, `stage` throws and site.js leaves the picture as it was.

const DEGREE = Math.PI / 180;
// the camera and the light of the pictures: tools/pictures/blender_studio.py
const VIEW = { right: 50, above: 16, half: Math.atan(18 / 80), air: 1.1 }; // half: an 80 mm lens before a film of 36 mm
const LOWEST = 2; // degrees above the floor
const HIGHEST = 62;
// a component is seen from nearer and from further above, where the lamps are brighter. Not from below: the library draws no undersides
const PART = { air: 0.88, highest: 86, brightness: 0.75, shadow: 1.15 };
const ROBOT = { air: VIEW.air, highest: HIGHEST, brightness: 1, shadow: 1.7 };
const ROOM = [0.86, 0.92, 1].map((part) => part * 0.46);
const LIGHTS = {
  front: { way: [1.2, 3, 2.6], size: 1.7, power: 165, colour: [1, 0.97, 0.93] },
  side: { way: [2.8, 1.2, -1.8], size: 1.6, power: 55, colour: [0.88, 0.94, 1] },
  back: { way: [-2.4, 2.8, -1.4], size: 1.4, power: 150, colour: [1, 1, 1] },
};

/** `show` is the figure with the picture, `files` the addresses of three.js, of the model and of its joints, and the name of the thing when
 * the picture may show another one. Returns what takes the stage down again. */
export default async function stage(show, files) {
  const canvas = document.createElement("canvas");
  const context = canvas.getContext("webgl2", { alpha: true, antialias: true });
  if (!context) throw new Error("no WebGL");
  const get = async (address, kind) => {
    const answer = await fetch(address);
    if (!answer.ok) throw new Error(`${answer.status} ${address}`);
    return answer[kind]();
  };
  const [K, about, content] = await Promise.all([import(files.three), get(files.joints, "json"), get(files.model, "arrayBuffer")]);
  const breath = () => new Promise((done) => setTimeout(done)); // between two heavy steps the page answers a tap
  await breath();
  const { scene: robot } = await new K.GLTFLoader().parseAsync(content, "");
  await breath();

  const shot = show.querySelector(".shot");
  const { radius } = about;
  const start = { ...VIEW, ...about.view }; // only a component has a view of its own
  const { air, highest, brightness, shadow } = about.view ? PART : ROBOT;
  const over = new AbortController(); // for what listens outside the canvas
  const { signal } = over;
  const middle = new K.Vector3(...about.middle);
  const paint = new K.WebGLRenderer({ canvas, context });
  paint.debug.checkShaderErrors = false; // it would write the notes of the graphics driver to the console
  paint.toneMapping = K.NeutralToneMapping;
  paint.toneMappingExposure = brightness;
  paint.shadowMap.enabled = true;
  paint.shadowMap.type = K.VSMShadowMap;
  await breath();
  const scene = studio(K, paint, middle, radius, shadow);
  await breath();
  scene.add(robot);
  robot.traverse((part) => (part.castShadow = part.receiveShadow = Boolean(part.isMesh)));
  const eye = new K.PerspectiveCamera(30, 1, radius / 20, radius * 40);

  // ---- the joints ----

  const sliders = [...show.querySelectorAll(".joints input")];
  const joints = about.joints.map((joint, index) => ({ ...joint, now: joint.start, goal: joint.start, slider: sliders[index] }));
  const bodies = new Map(); // what moves, with its place and turn in the start pose and what moves it
  const moves = ({ node: name, kind, axis, at }, way) => {
    const node = robot.getObjectByName(name);
    if (!bodies.has(node)) bodies.set(node, { place: node.position.clone(), turn: node.quaternion.clone(), moves: [] });
    const unit = kind === "hinge" ? DEGREE : 0.001; // the file has degrees and millimetres
    bodies.get(node).moves.push({ kind, axis: new K.Vector3(...axis), at: new K.Vector3(...at), way: () => way() * unit });
  };
  for (const joint of joints) {
    moves(joint, () => joint.now - joint.start);
    // what is coupled to it, such as the other finger of a gripper
    for (const other of joint.with ?? []) {
      const value = (x) => other.curve.reduceRight((sum, part) => sum * x + part, 0);
      moves(other, () => value(joint.now) - value(joint.start));
    }
  }
  const turn = new K.Quaternion();
  const step = new K.Vector3();

  function pose() {
    for (const [node, start] of bodies) {
      node.position.copy(start.place);
      node.quaternion.copy(start.turn);
      for (const { kind, axis, at, way } of start.moves) {
        if (kind === "slide") node.position.add(step.copy(axis).multiplyScalar(way()).applyQuaternion(node.quaternion));
        else {
          node.position.add(step.copy(at).applyQuaternion(node.quaternion));
          node.quaternion.multiply(turn.setFromAxisAngle(axis, way()));
          node.position.sub(step.copy(at).applyQuaternion(node.quaternion));
        }
      }
    }
    robot.updateMatrixWorld(true);
  }

  function tell({ slider, kind }, value) {
    slider.value = value;
    slider.setAttribute("aria-valuetext", `${slider.value}${kind === "hinge" ? "°" : " mm"}`);
  }

  // ---- the camera: it stands where the picture was taken, and steps back when an arm would leave the stage ----

  const view = { right: start.right, above: start.above, back: 0 };
  const goal = { right: start.right, above: start.above };
  const corners = [];
  robot.traverse((part) => {
    if (!part.isMesh) return;
    part.geometry.computeBoundingBox();
    const { min, max } = part.geometry.boundingBox;
    for (let n = 0; n < 8; n++) corners.push({ part, corner: new K.Vector3(n & 1 ? max.x : min.x, n & 2 ? max.y : min.y, n & 4 ? max.z : min.z) });
  });
  const near = (radius / Math.sin(VIEW.half)) * air;

  function look(back) {
    const [right, above] = [view.right * DEGREE, view.above * DEGREE];
    eye.position.set(Math.cos(right) * Math.cos(above), Math.sin(above), Math.sin(right) * Math.cos(above)).multiplyScalar(near + back).add(middle);
    eye.lookAt(middle);
    eye.updateMatrixWorld();
  }

  /** How far the camera must step back so that the whole robot is seen. */
  function needed() {
    look(0);
    const high = Math.tan((eye.fov / 2) * DEGREE) * 0.96;
    let most = 0;
    for (const { part, corner } of corners) {
      step.copy(corner).applyMatrix4(part.matrixWorld).applyMatrix4(eye.matrixWorldInverse);
      most = Math.max(most, Math.abs(step.y) / high + step.z, Math.abs(step.x) / (high * eye.aspect) + step.z);
    }
    return most;
  }

  // ---- the loop: it draws only while something moves and somebody can see it ----

  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const swaying = joints.filter((joint) => joint.sway);
  let touched = false;
  let seen = true;
  let frame = 0;
  let before = 0;
  let played = 0; // seconds that it has moved by itself

  /** The slow movement until somebody touches the robot. Every joint has its own beat, so that it never looks like a machine test. */
  function sway(seconds) {
    played += seconds;
    const swell = Math.min(1, played / 2);
    swaying.forEach((joint, index) => (joint.goal = joint.start + joint.sway * swell * Math.sin(played / (2.3 - (index % 4) * 0.25))));
    if (!swaying.length) goal.right = start.right + 30 * swell * Math.sin(played / 3.5);
  }

  function draw(now) {
    frame = 0;
    const seconds = Math.min(0.05, Math.max(0, (now - before) / 1000));
    before = now;
    const alone = !touched && !still.matches;
    if (alone) sway(seconds);
    const share = still.matches ? 1 : 1 - Math.exp(-seconds * 11);
    let far = 0;
    const move = (thing, name, to) => {
      const left = to - thing[name];
      thing[name] = Math.abs(left) < 0.01 ? to : thing[name] + left * share;
      far = Math.max(far, Math.abs(to - thing[name]));
    };
    for (const joint of joints) {
      move(joint, "now", joint.goal);
      if (alone) tell(joint, joint.now);
    }
    move(view, "right", goal.right);
    move(view, "above", goal.above);
    pose();
    const back = needed();
    view.back += (back - view.back) * share;
    if (Math.abs(back - view.back) < radius / 1000) view.back = back;
    else far = 1;
    look(view.back);
    paint.render(scene, eye);
    if (alone || far) wake();
  }

  function wake() {
    if (!frame && seen && !document.hidden) frame = requestAnimationFrame(draw);
  }

  function touch() {
    if (touched) return;
    touched = true;
    for (const joint of joints) joint.goal = joint.now;
    goal.right = view.right;
  }

  function fit() {
    const { clientWidth: width, clientHeight: height } = canvas;
    if (!width || !height) return;
    eye.aspect = width / height;
    // the picture is a square in the middle of the stage: the same share of the shorter side
    eye.fov = (2 * Math.atan(Math.tan(VIEW.half) / Math.min(1, eye.aspect))) / DEGREE;
    eye.updateProjectionMatrix();
    paint.setPixelRatio(Math.min(devicePixelRatio, 2));
    paint.setSize(width, height, false);
    cancelAnimationFrame(frame);
    draw(performance.now()); // at once: a new size empties the canvas
  }

  // ---- the hand: drag, arrow keys, sliders ----

  let drag = null;
  canvas.addEventListener("pointerdown", (event) => {
    if (!event.isPrimary || event.button) return;
    drag = { x: event.clientX, y: event.clientY, going: false };
  });
  canvas.addEventListener("pointermove", (event) => {
    if (!drag || !event.isPrimary) return;
    const [x, y] = [event.clientX - drag.x, event.clientY - drag.y];
    if (!drag.going) {
      // a finger that goes up or down scrolls the page
      if (Math.abs(x) < 4 && (event.pointerType === "touch" || Math.abs(y) < 4)) return;
      drag.going = true;
      canvas.setPointerCapture(event.pointerId);
      touch();
    }
    const degrees = 360 / canvas.clientHeight;
    lookFrom(goal.right + x * degrees, goal.above + y * degrees);
    Object.assign(drag, { x: event.clientX, y: event.clientY });
  });
  for (const name of ["pointerup", "pointercancel"]) canvas.addEventListener(name, () => (drag = null));
  canvas.addEventListener("keydown", (event) => {
    const way = { ArrowLeft: [-10, 0], ArrowRight: [10, 0], ArrowUp: [0, 5], ArrowDown: [0, -5] }[event.key];
    if (!way || event.altKey || event.ctrlKey || event.metaKey) return;
    event.preventDefault();
    touch();
    lookFrom(goal.right + way[0], goal.above + way[1]);
  });

  function lookFrom(right, above) {
    goal.right = right;
    goal.above = Math.min(highest, Math.max(LOWEST, above));
    wake();
  }

  for (const joint of joints) {
    joint.slider.addEventListener("focus", touch); // it must not move away under the keyboard
    joint.slider.addEventListener("pointerdown", touch);
    joint.slider.addEventListener("input", () => {
      touch();
      joint.goal = Number(joint.slider.value);
      tell(joint, joint.goal);
      wake();
    });
  }

  // ---- the change from the picture to the robot ----

  canvas.tabIndex = 0;
  canvas.setAttribute("role", "application");
  canvas.setAttribute("aria-label", `${files.name ?? shot.querySelector("img").alt} in 3D. The arrow keys turn it.`);
  const lost = () => {
    seen = false;
    cancelAnimationFrame(frame);
    files.failed();
  };
  canvas.addEventListener("webglcontextlost", lost, { signal });
  await paint.compileAsync(scene, eye);
  await breath();
  shot.append(canvas);
  for (const joint of joints) {
    tell(joint, joint.start);
    joint.slider.disabled = false;
  }
  before = performance.now();
  fit();
  const size = new ResizeObserver(fit);
  size.observe(canvas);
  const sight = new IntersectionObserver((entries) => {
    seen = entries.at(-1).isIntersecting;
    wake();
  });
  sight.observe(canvas);
  document.addEventListener("visibilitychange", wake, { signal });
  still.addEventListener("change", wake, { signal });
  show.classList.add("live");
  return () => {
    over.abort();
    size.disconnect();
    sight.disconnect();
    seen = false;
    cancelAnimationFrame(frame);
    paint.dispose();
    paint.forceContextLoss(); // a browser keeps only a few of them
    canvas.remove();
  };
}

/** The room of the pictures. The lights in front and behind cast the shadows; the rest is a picture of the room, which lights the robot from all sides. */
function studio(K, paint, middle, radius, shadow) {
  const room = new K.Scene();
  const glow = (colour, strength) => new K.MeshBasicMaterial({ color: new K.Color().setRGB(...colour.map((part) => part * strength)), side: K.DoubleSide });
  room.add(new K.Mesh(new K.SphereGeometry(12, 32, 16), glow(ROOM, 1)));
  const floor = new K.Mesh(new K.PlaneGeometry(24, 24), glow([1, 1, 1], 0.9));
  floor.rotation.x = -Math.PI / 2;
  floor.position.y = -0.6;
  room.add(floor);
  const { way, size, power, colour } = LIGHTS.side;
  const lamp = new K.Mesh(new K.PlaneGeometry(size, size), glow(colour, power / (Math.PI * size * size)));
  lamp.position.set(...way);
  lamp.lookAt(0, 0, 0);
  room.add(lamp);
  const scene = new K.Scene();
  const maker = new K.PMREMGenerator(paint);
  scene.environment = maker.fromScene(room).texture;
  maker.dispose();

  const wide = 3.6 * radius; // as far as a stretched arm and its shadow reach
  for (const { way, power, colour } of [LIGHTS.front, LIGHTS.back]) {
    const from = new K.Vector3(...way);
    const sun = new K.DirectionalLight(new K.Color().setRGB(...colour), power / (Math.PI * from.lengthSq()));
    sun.target.position.copy(middle);
    sun.position.copy(from).multiplyScalar(radius).add(middle);
    sun.castShadow = true;
    sun.shadow.mapSize.set(1024, 1024);
    Object.assign(sun.shadow, { radius: 14, blurSamples: 20, bias: -0.0006 });
    const edge = wide + middle.y;
    Object.assign(sun.shadow.camera, { left: -edge, right: edge, top: edge, bottom: -edge, near: radius / 4, far: 9 * radius });
    scene.add(sun, sun.target);
  }
  // no wider than the light of the lamps, or the edge of their shadow maps is seen as a line
  const shade = new K.ShadowMaterial({ color: 0x0b1524, opacity: 0.19 });
  shade.onBeforeCompile = (shader) => {
    // the shadow runs out before the stage ends, as in the pictures
    shader.vertexShader = shader.vertexShader.replace("void main() {", "varying vec2 vSpot;\nvoid main() {\nvSpot = position.xy;");
    shader.fragmentShader = shader.fragmentShader
      .replace("void main() {", "varying vec2 vSpot;\nvoid main() {")
      .replace(/}\s*$/, `gl_FragColor.a *= 1.0 - smoothstep(${(0.4 * radius).toFixed(4)}, ${(shadow * radius).toFixed(4)}, length(vSpot));\n}`);
  };
  const ground = new K.Mesh(new K.CircleGeometry(wide, 48), shade);
  ground.rotation.x = -Math.PI / 2;
  ground.receiveShadow = true;
  scene.add(ground);
  return scene;
}
