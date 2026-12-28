// The search: what fits the words that somebody types, and the list of results in the window. site.js opens the window and fetches this file
// with search.json when it does so for the first time. search_test.py runs prepare() and find() without a browser.

const SHOWN = 9;
const CARD = 0.7; // a card in a list, such as a tool of the AI toolbox, counts less than a page of its own
const THING = 1.2; // who types jetson wants the computer first, and then the programs for it
const FAULT = 2; // a fault counts more when somebody writes that something is wrong
const TROUBLE = /\b(not|no|cannot|can't|won't|doesn't|wrong|broken|fails?|stuck|never)\b/;

// ---- what fits ----

const SMALL = new Set("a an and are can do does for how i in is it me my not of on or that the to what where which with".split(" ")); // they say nothing, unless nothing else is typed

const flat = (text) => text.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, " ").trim();
const tight = (text) => flat(text).replaceAll(" ", "");
/** A word without its plural: batteries, battery. */
const one = (word) => (word.length > 5 && word.endsWith("ies") ? word.slice(0, -3) + "y" : word.length > 3 && word.endsWith("s") ? word.slice(0, -1) : word);
const singular = (text) => text.split(" ").map(one).join(" ");

/** What an entry is searched by. Each text starts with a space, so that " arm" is found at the start of a word only. */
function searchable([url, title, section, about, words, picture, number], sections) {
  const name = flat(title);
  const parts = name.split(" ");
  const withHyphens = words.match(/[\p{L}\p{N}]+(?:-[\p{L}\p{N}]+)+/gu) ?? []; // somebody types so101 for so-101
  const padded = (text) => ` ${text} ${singular(text)} `;
  return {
    page: { url, title, section: sections[section], about, picture, number },
    names: new Set([name, singular(name), tight(name)]),
    title: ` ${singular(name)} `,
    length: tight(name).length,
    ends: parts.map((_, start) => " " + parts.slice(start).join("")).join(""), // " soarm102 arm102 102"
    words: padded(flat(words)) + withHyphens.map(tight).join(" "),
    about: padded(flat(about)),
    section: padded(flat(sections[section])),
  };
}

/** search.json, ready to be searched. */
export const prepare = ({ sections, pages, related }) => ({ entries: pages.map((page) => searchable(page, sections)), related });

/** More for the start of a word than for its middle. In the middle a short word means nothing: imu in simulation, arm in swarm. */
const within = (text, word, start, middle) => (text.includes(" " + word) ? start : word.length > 3 && text.includes(word) ? middle : 0);

function points(entry, word) {
  const joined = word.replaceAll(" ", "");
  let title = entry.names.has(word) || entry.names.has(joined) ? 40 : 0;
  if (entry.title.includes(` ${word} `)) title += 14;
  else title += within(entry.ends, joined, 8, 4) || (entry.title.includes(word + " ") ? 4 : 0); // vla in OpenVLA
  if (title) title += (6 * joined.length) / entry.length; // the more of the title it is, the better
  const about = title ? 0 : within(entry.about, word, 3, 1); // a summary need not repeat what the title says
  return title + about + within(entry.words, word, 5, 2) + within(entry.section, word, 2, 0);
}

/** The pages that hold the most of the words, the best first. */
export function find({ entries, related }, question) {
  const typed = flat(question).split(" ").filter(Boolean);
  const telling = typed.filter((word) => !SMALL.has(word));
  const words = (telling.length ? telling : typed).map(one);
  const joined = words.join("");
  const trouble = TROUBLE.test(question.toLowerCase());
  const weight = ({ url, number }) => (trouble && number === "fault" ? FAULT : url.includes("#") ? CARD : url.startsWith("wiki/components/") ? THING : 1);
  const each = words.map((word) => {
    const others = related[word] ?? [];
    return entries.map((entry) => points(entry, word) + 0.7 * Math.max(0, ...others.map((other) => points(entry, other))));
  });
  // a word that stands on nearly every page, such as robot, says less than a rare one
  const weights = each.map((list) => 1 - Math.log(1 + list.filter(Boolean).length) / Math.log(2 + entries.length));
  const found = entries.map(({ page, ends }, at) => ({
    page,
    hits: each.filter((list) => list[at]).length,
    sum: weight(page) * each.reduce((sum, list, word) => sum + weights[word] * list[at], words.length > 1 && ends.includes(joined) ? 30 : 0),
  }));
  const most = Math.max(1, ...found.map(({ hits }) => hits));
  return found
    .filter(({ hits }) => hits === most)
    .sort((a, b) => b.sum - a.sum)
    .map(({ page }) => page);
}

// ---- the window ----

const counted = (size) => (size ? `${size} result${size > 1 ? "s" : ""}` : "No results");

/** Brings the window of site.js to life. Returns what draws its list, for each time that it opens. */
export function start(box, data, root) {
  const all = prepare(data);
  const starts = all.entries.slice(0, data.starts).map(({ page }) => page); // the sections, before somebody types
  const input = box.querySelector("input");
  const list = box.querySelector(".results");
  const none = box.querySelector(".none");
  const status = box.querySelector("[role=status]");
  const made = new Map(); // page -> its row, so that its picture does not flicker while somebody types
  let rows = [];
  let at = 0;
  let wait;

  const span = (className, text) => Object.assign(document.createElement("span"), { className, textContent: text });
  const make = (page) => {
    const row = Object.assign(document.createElement("a"), { href: root + page.url, id: `found-${made.size}`, tabIndex: -1 });
    row.setAttribute("role", "option");
    row.innerHTML = data.pictures[page.picture].replace(' src="', `$&${root}`);
    const name = span("title", page.title);
    if (page.section) name.append("\u2002", span("from", page.section));
    const words = span("words", "");
    words.append(name, " ", span("about", page.about));
    row.append(words, " ", span("number", page.number));
    made.set(page, row);
    return row;
  };
  const choose = (number) => {
    rows[at]?.setAttribute("aria-selected", false);
    at = number;
    rows[at]?.setAttribute("aria-selected", true);
    if (rows[at]) input.setAttribute("aria-activedescendant", rows[at].id);
    else input.removeAttribute("aria-activedescendant");
  };

  const draw = () => {
    const question = input.value.trim();
    const found = question ? find(all, question) : starts;
    choose(-1);
    rows = found.slice(0, SHOWN).map((page) => made.get(page) ?? make(page));
    list.replaceChildren(...rows);
    list.scrollTop = 0;
    input.setAttribute("aria-expanded", rows.length > 0);
    choose(0);

    none.hidden = rows.length > 0;
    none.querySelector("p").textContent = `Nothing fits “${question}”. Try another word, or look here:`;
    const everywhere = none.querySelector(".everywhere");
    everywhere.hidden = false;
    everywhere.href = "https://github.com/search?type=code&q=" + encodeURIComponent(`repo:jewel-nath/robotics-wiki ${question}`);

    clearTimeout(wait); // a screen reader hears the number when the typing rests
    const more = found.length > SHOWN ? `, the first ${SHOWN} are shown` : "";
    wait = setTimeout(() => (status.textContent = question ? counted(found.length) + more : ""), 500);
  };

  input.addEventListener("input", draw);
  input.addEventListener("keydown", (event) => {
    if (event.isComposing || !rows.length) return;
    const step = { ArrowDown: 1, ArrowUp: -1 }[event.key];
    if (step) {
      event.preventDefault();
      choose((at + step + rows.length) % rows.length);
      rows[at].scrollIntoView({ block: "nearest" });
    } else if (event.key === "Enter") {
      event.preventDefault();
      const { ctrlKey, metaKey, shiftKey } = event; // as on every link: a new tab, a new window
      rows[at].dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true, ctrlKey, metaKey, shiftKey }));
    }
  });
  list.addEventListener("pointermove", (event) => {
    const over = rows.indexOf(event.target.closest("a"));
    if (over >= 0 && over !== at) choose(over);
  });
  return draw;
}
