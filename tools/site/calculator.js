// A calculator on the page of a concept. Its formula is no copy: build_site.py translates the function `calculate` of tools/calc/<name>.py into
// calc/<name>.js, and calculators_test.py compares the answers of both. This file reads the fields and shows the results.

/** Three digits that count, as tools/calc/calculator.py writes them: 0.0381, 3.81, 38.1, 381, 3812. */
export function shown(value) {
  if (typeof value === "string") return value;
  const size = Math.abs(value);
  const places = size >= 100 ? 0 : size >= 10 ? 1 : size >= 1 || size === 0 ? 2 : Math.min(9, 2 - Math.floor(Math.log10(size)));
  const text = (Math.floor(size * 10 ** places + 0.5) / 10 ** places).toFixed(places);
  return value < 0 && Number(text) ? `-${text}` : text;
}

async function start(form) {
  const { calculate } = await import(new URL(form.dataset.script, document.baseURI).href);
  const fields = [...form.querySelectorAll("input, select")];
  const outputs = [...form.querySelectorAll("output")];
  const status = form.querySelector("[role=status]");

  /** What is wrong with a field, or "". */
  const fault = (field) => {
    if (field.tagName === "SELECT" || field.validity.valid) return "";
    const name = field.labels[0].firstElementChild.textContent;
    return field.validity.stepMismatch ? `${name} must be a whole number` : `${name} must be from ${field.min} to ${field.max} ${field.dataset.unit}`.trim();
  };
  const draw = () => {
    const wrong = fields.map(fault);
    fields.forEach((field, place) => field.setAttribute("aria-invalid", Boolean(wrong[place])));
    let text = wrong.find(Boolean) ?? "";
    let found = {};
    if (!text) {
      try {
        found = calculate(...fields.map((field) => (field.tagName === "SELECT" ? field.value : field.valueAsNumber)));
        const empty = outputs.find(({ name }) => typeof found[name] !== "string" && !Number.isFinite(found[name]));
        if (empty) throw new Error(`${empty.name.replaceAll("_", " ")} has no value for these numbers`);
      } catch (error) {
        [text, found] = [error.message, {}];
      }
    }
    for (const output of outputs) output.textContent = output.name in found ? shown(found[output.name]) : "—";
    status.textContent = text && `${text[0].toUpperCase()}${text.slice(1)}.`;
  };
  form.addEventListener("input", draw);
  form.addEventListener("submit", (event) => event.preventDefault());
  form.addEventListener("reset", () => setTimeout(draw)); // after the browser has put the old numbers back
  draw(); // a browser keeps what somebody typed before
}

if (globalThis.document) for (const form of document.querySelectorAll("form.calc")) start(form);
