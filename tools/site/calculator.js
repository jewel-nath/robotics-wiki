// A calculator on the page of a concept. Its formula is no copy: build_site.py translates the functions `calculate` and `curve` of tools/calc/<name>.py
// into calc/<name>.js, and calculators_test.py compares the answers of both. This file reads the fields, and shows the results and the curve.

/** Three digits that count, as tools/calc/calculator.py writes them: 0.0381, 3.81, 38.1, 381, 3812. With `places`, at most so many behind the point. */
export function shown(value, places) {
  if (typeof value === "string") return value;
  const size = Math.abs(value) > 1e-9 ? Math.abs(value) : 0;
  if (Number.isInteger(places)) {
    const text = String(Number(size.toFixed(places)));
    return value < 0 && Number(text) ? `-${text}` : text;
  }
  const digits = size >= 100 ? 0 : size >= 10 ? 1 : size >= 1 || size === 0 ? 2 : Math.min(9, 2 - Math.floor(Math.log10(size)));
  const text = (Math.floor(size * 10 ** digits + 0.5) / 10 ** digits).toFixed(digits);
  return value < 0 && Number(text) ? `-${text}` : text;
}

/** The number that somebody typed, 0.5 or 0,5. But 1,200 may be a thousand or a little more than one, so it is refused, as calculator.py does. */
export function number(text, label) {
  text = text.trim();
  if (/^[+-]?[1-9]\d{0,2}(,\d{3})+(\.\d*)?$/.test(text)) throw new Error(`${label}: write ${text} without a comma, or with a point if it is a decimal`);
  const plain = text.includes(".") ? text : text.replaceAll(",", ".");
  if (!/^[+-]?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$/i.test(plain)) throw new Error(`${label} must be a number`);
  return Number(plain);
}

/** The value of a field, or an Error that says what is wrong with it. */
function read(field) {
  if (field.tagName === "SELECT") return field.value;
  const label = field.labels[0].firstElementChild.textContent;
  const { min, max, unit, whole } = field.dataset;
  const value = number(field.value, label);
  if (!(value >= Number(min) && value <= Number(max))) throw new Error(`${label} must be from ${min} to ${max} ${unit}`.trim());
  if (whole && !Number.isInteger(value)) throw new Error(`${label} must be a whole number`);
  return value;
}

/** Round numbers between two ends, about five of them. */
function marks(low, high) {
  const rough = (high - low) / 5;
  const power = 10 ** Math.floor(Math.log10(rough));
  const step = [1, 2, 5, 10].map((one) => one * power).find((one) => one >= rough);
  const all = [];
  for (let at = Math.ceil(low / step); at * step <= high * 1.0001; at += 1) all.push(Number((at * step).toPrecision(6)));
  return all;
}

function drawing(points) {
  const [wide, high, left, foot] = [640, 270, 52, 30];
  const values = points.flatMap((point) => point.slice(1));
  const low = Math.min(0, ...values), top = Math.max(...values) * 1.06 || 1, end = points.at(-1)[0];
  const x = (value) => left + (value / end) * (wide - left - 12);
  const y = (value) => high - foot - ((value - low) / (top - low)) * (high - foot - 10);
  const across = marks(0, end).map((at) => `<text x="${x(at)}" y="${high - 8}" text-anchor="middle">${at}</text>`);
  const up = marks(low, top).map((at) => `<path class="grid" d="M${left} ${y(at)}H${wide - 12}"/><text x="${left - 8}" y="${y(at) + 5}" text-anchor="end">${at}</text>`);
  const every = Math.ceil(points.length / 1200); // more points than the screen has places for
  const lines = points[0].slice(1).map((_, line) => `<path class="line line-${line + 1}" d="M${points.filter((_, at) => at % every === 0 || at === points.length - 1).map((point) => `${x(point[0]).toFixed(1)} ${y(point[line + 1]).toFixed(1)}`).join("L")}"/>`);
  return `${up.join("")}${across.join("")}${lines.join("")}`;
}

async function start(form) {
  const { calculate, curve } = await import(new URL(form.dataset.script, document.baseURI).href);
  const fields = [...form.querySelectorAll("input, select")];
  const outputs = [...form.querySelectorAll("output")];
  const status = form.querySelector("[role=status]");
  const picture = form.parentElement.querySelector(".curve");

  const draw = () => {
    let text = "";
    let found = {};
    const values = fields.map((field) => {
      let fault = "";
      try {
        return read(field);
      } catch (error) {
        fault = error.message;
        text ||= fault;
      } finally {
        field.setAttribute("aria-invalid", Boolean(fault));
      }
    });
    if (!text) {
      try {
        found = calculate(...values);
        const empty = outputs.find(({ name }) => typeof found[name] !== "string" && !Number.isFinite(found[name]));
        if (empty) throw new Error(`${empty.name.replaceAll("_", " ")} has no value for these numbers`);
      } catch (error) {
        [text, found] = [error.message, {}];
      }
    }
    for (const output of outputs) {
      const value = found[output.name];
      output.textContent = output.name in found ? shown(value, output.dataset.places && Number(output.dataset.places)) : "—";
      output.nextElementSibling.hidden = typeof value === "string"; // a word has no unit
    }
    status.textContent = text && `${text[0].toUpperCase()}${text.slice(1)}.`;
    if (picture) {
      picture.hidden = Boolean(text);
      if (!text) picture.querySelector("svg").innerHTML = drawing(curve(...values));
    }
  };
  form.addEventListener("input", draw);
  form.addEventListener("submit", (event) => event.preventDefault());
  form.addEventListener("reset", () => setTimeout(draw)); // after the browser has put the old numbers back
  draw(); // a browser keeps what somebody typed before
}

if (globalThis.document) for (const form of document.querySelectorAll("form.calc")) start(form);
