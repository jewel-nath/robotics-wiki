// The list of a section of text pages: a field that filters it by words, and a table as its second view. The builder writes all entries and
// rows into the page, and gives the field only to a long list. The address holds both: ?find=lidar&view=table
// The robot models and the faults use it too. They have no table, and a fault opens when it is asked for or when few are left.
{
  const list = document.querySelector(".names");
  const field = list.querySelector("[name=find]");
  const status = list.querySelector("[role=status]");
  const none = list.querySelector(".none");
  const groups = [...list.querySelectorAll(".groups section")];
  const bodies = [...list.querySelectorAll(".in-table tbody")];
  const views = [...list.querySelectorAll("button[data-view]")];
  const rows = new Map(bodies.flatMap((body) => [...body.rows]).map((row) => [row.querySelector("td a")?.href, row]));
  const entries = [...list.querySelectorAll(".groups [data-words]")].map((item) => {
    const row = rows.get(item.querySelector("a").href);
    return { item, row, text: `${item.textContent} ${item.dataset.words} ${row?.textContent ?? ""}`.toLowerCase() };
  });
  const SMALL = new Set(["a", "an", "and", "at", "but", "do", "does", "in", "is", "it", "its", "my", "of", "on", "the", "to", "when"]);
  const FEW = 3; // so many faults open by themselves
  let view = "list";

  function draw() {
    const words = field?.value.toLowerCase().split(/[\s,.?!]+/).filter((word) => word && !SMALL.has(word)) ?? [];
    let shown = 0;
    for (const { item, row, text } of entries) {
      const fits = words.every((word) => text.includes(word));
      item.hidden = !fits;
      if (row) row.hidden = !fits;
      shown += fits;
    }
    for (const { item } of entries) if (item.firstElementChild.tagName === "DETAILS") item.firstElementChild.open = words.length > 0 && shown <= FEW && !item.hidden;
    for (const group of groups) group.hidden = !group.querySelector("[data-words]:not([hidden])");
    for (const body of bodies) body.hidden = !body.querySelector("tr:not(.group, [hidden])");
    list.dataset.view = view;
    for (const button of views) button.setAttribute("aria-pressed", button.dataset.view === view);
    const count = shown === entries.length ? status.dataset.all : shown ? `${shown} of ${status.dataset.all}` : "Nothing fits";
    if (status.textContent !== count) status.textContent = count;
    none.hidden = shown > 0;
  }

  function read() {
    const query = new URLSearchParams(location.search);
    if (field) field.value = query.get("find") ?? "";
    view = query.get("view") === "table" ? "table" : "list";
    draw();
  }

  function address() {
    const query = new URLSearchParams();
    if (field?.value.trim()) query.set("find", field.value.trim());
    if (view === "table") query.set("view", view);
    return location.pathname + (query.size ? `?${query}` : "");
  }

  let wait; // until the typing rests: a browser refuses hundreds of new addresses in a few seconds
  field?.addEventListener("input", () => {
    draw();
    clearTimeout(wait);
    wait = setTimeout(() => history.replaceState(null, "", address()), 250);
  });
  list.querySelector(".filters").addEventListener("submit", (event) => event.preventDefault());
  for (const button of views) {
    button.addEventListener("click", () => {
      if (view === button.dataset.view) return;
      clearTimeout(wait);
      view = button.dataset.view;
      draw();
      history.pushState(null, "", address());
    });
  }
  none.querySelector("button")?.addEventListener("click", () => {
    field.value = "";
    draw();
    history.replaceState(null, "", address());
    field.focus();
  });
  /** Opens the fault that the address names, for whoever comes from the search or from another page. */
  function open() {
    const item = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (item?.firstElementChild?.tagName !== "DETAILS") return;
    item.firstElementChild.open = true;
    item.scrollIntoView();
  }

  addEventListener("popstate", () => {
    clearTimeout(wait);
    read();
    open();
  });
  read();
  open();
}
