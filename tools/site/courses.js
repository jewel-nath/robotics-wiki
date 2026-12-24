// The list of all courses. listing.js filters and sorts; a course may belong to two stages.
{
  const cards = document.querySelector(".listing .cards").children;
  const rows = document.querySelector(".in-table tbody").rows;
  const courses = JSON.parse(document.querySelector("#course-data").textContent); // in the order of the page
  courses.forEach((course, place) => Object.assign(course, { place, card: cards[place], row: rows[place] }));

  listing({
    things: courses,
    noun: "course",
    group: "stage",
    start: { stage: "", level: "", kind: "", free: false, norobot: false, sort: "path", view: "cards" },
    fits: (course, state) =>
      (!state.stage || state.stage.split(",").some((stage) => course.stages.includes(stage))) &&
      (!state.level || course.level === state.level) &&
      (!state.kind || course.kind === state.kind) &&
      (!state.free || course.free) &&
      (!state.norobot || !course.robot),
    orders: { path: (a, b) => a.place - b.place, level: (a, b) => a.hard - b.hard, newest: (a, b) => b.year - a.year, name: byName },
  });
}
