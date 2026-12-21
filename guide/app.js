// Renders one lesson module (guide/modules/<id>.json) into the page.
// Everything is built with textContent, never innerHTML, so module text cannot inject markup.
"use strict";

const root = document.getElementById("lesson");
const tabs = document.getElementById("tabs");

/** Make an element with attributes and children (strings become text nodes). */
function el(tag, attrs, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs || {})) {
    if (value !== undefined) node.setAttribute(key, value);
  }
  for (const child of children.flat()) {
    node.append(child instanceof Node ? child : document.createTextNode(String(child)));
  }
  return node;
}

/** Turn `code` and **bold** in a string into nodes. */
function inline(text) {
  const parts = text.split(/(`[^`]+`|\*\*[^*]+\*\*)/g).filter(Boolean);
  return parts.map((part) => {
    if (part.startsWith("`")) return el("code", {}, part.slice(1, -1));
    if (part.startsWith("**")) return el("strong", {}, part.slice(2, -2));
    return part;
  });
}

/** Seconds to m:ss, or h:mm:ss for an hour or more. */
function formatTime(seconds) {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  const s = String(seconds % 60).padStart(2, "0");
  return h ? `${h}:${String(m).padStart(2, "0")}:${s}` : `${m}:${s}`;
}

function external(href, ...children) {
  return el("a", { href, target: "_blank", rel: "noopener noreferrer" }, ...children);
}

function videoCard(video) {
  const url = `https://www.youtube.com/watch?v=${video.id}`;
  const chapters = video.chapters.length
    ? el(
        "ul",
        { class: "chapters" },
        video.chapters.map((ch) =>
          el(
            "li",
            {},
            external(`${url}&t=${ch.t}s`, formatTime(ch.t)),
            el("span", { class: ch.watch ? "" : "skip" }, ch.label),
            el("span", { class: ch.watch ? "tag on" : "tag" }, ch.watch ? "watch" : "skip for now"),
          ),
        ),
      )
    : el("p", { class: "nochap" }, "No chapters are published for this video.");
  return el(
    "article",
    { class: "card" },
    el("h4", {}, external(url, video.title)),
    el("p", { class: "meta" }, `${video.channel} \u00b7 ${video.published} \u00b7 ${formatTime(video.length_s)}`),
    el("p", { class: "why" }, inline(video.why)),
    chapters,
  );
}

function linkList(items) {
  return el(
    "ul",
    { class: "links" },
    items.map((item) =>
      el(
        "li",
        {},
        external(item.url, item.title),
        el("span", { class: "src" }, item.source),
        el("p", {}, inline(item.note)),
      ),
    ),
  );
}

function conceptCard(concept) {
  const card = el("article", { class: "card concept" }, el("h4", {}, concept.title));
  for (const paragraph of concept.body) card.append(el("p", {}, inline(paragraph)));
  if (concept.code) card.append(el("pre", {}, el("code", {}, concept.code)));
  return card;
}

function fileCard(file) {
  return el(
    "article",
    { class: "card file" },
    el("p", {}, el("code", { class: "path" }, file.path), " ", el("span", { class: file.kind === "edit" ? "tag on" : "tag" }, file.kind === "edit" ? "you edit" : "generated")),
    el("p", {}, el("b", {}, "What"), inline(file.what)),
    el("p", {}, el("b", {}, "Check"), inline(file.check)),
  );
}

function section(id, title, ...content) {
  return el("section", { id }, el("h3", {}, title), ...content);
}

/** One item of a flow lesson: an explanation, a numbered step, a video, or a reading.
 *  `stepId` (such as "L01.s3") is where a step's tick, comment and answer are saved. */
function flowItem(item, stepId) {
  if (item.type === "step") {
    const box = el("li", { class: "flowstep" }, el("p", { class: "do" }, inline(item.do)), el("p", { class: "expect" }, el("b", {}, "You should see"), inline(item.expect)));
    if (item.code) box.append(el("pre", {}, el("code", {}, item.code)));
    if (item.if_fails) box.append(el("p", { class: "fails" }, el("b", {}, "If not"), inline(item.if_fails)));
    box.append(progressControls(stepId, item.answer));
    return box;
  }
  const need = item.required ? "needed" : "optional";
  if (item.type === "explain") return el("li", { class: "flowexplain" }, conceptCard(item));
  if (item.type === "video") return el("li", { class: "flowextra" }, el("p", { class: "when" }, el("span", { class: item.required ? "tag on" : "tag" }, `Extra \u00b7 ${need}`), " ", inline(item.when)), videoCard(item));
  return el("li", { class: "flowextra" }, el("p", { class: "when" }, el("span", { class: item.required ? "tag on" : "tag" }, `Extra \u00b7 ${need}`)), linkList([item]));
}

function renderFlow(mod) {
  let number = 0;
  const items = mod.flow.map((item) => {
    const isStep = item.type === "step";
    if (isStep) number += 1;
    const node = flowItem(item, `${mod.id}.s${number}`);
    if (isStep) node.dataset.n = String(number);
    return node;
  });
  root.replaceChildren(
    el("p", { class: "id" }, mod.id),
    el("h2", {}, mod.title),
    el("p", { class: "goal" }, mod.goal),
    el("div", { class: "done" }, el("h3", {}, "Done when"), el("ul", {}, mod.done_when.map((d) => el("li", {}, inline(d))))),
    section("flow", "The lesson, in order", el("ol", { class: "flow" }, items)),
    section("files", "Files", el("div", { class: "stack" }, mod.files_to_fill.map(fileCard))),
    section("notebook", "Ask the notebook", el("p", {}, "Put these questions to your own notebook of sources, and check its answers against the readings above."), el("ul", { class: "notebook" }, mod.ask_notebook.map((q) => el("li", {}, q)))),
  );
  fillProgress(root);
  document.title = `${mod.id} ${mod.title} \u00b7 STM32U5 Learning Guide`;
}

function renderModule(mod) {
  if (mod.flow) return renderFlow(mod);
  const reads = mod.read.filter((r) => r.kind === "read");
  const installs = mod.read.filter((r) => r.kind === "install");
  const sections = [
    ["watch", "Watch"],
    ["read", installs.length ? "Read and install" : "Read"],
    ["concepts", "Concepts"],
    ["steps", "Steps"],
    ["files", "Files"],
    ["notebook", "Ask the notebook"],
  ];
  const readContent = [linkList(reads)];
  if (installs.length) readContent.push(el("p", { class: "sub" }, "Install from"), linkList(installs));

  root.replaceChildren(
    el("p", { class: "id" }, mod.id),
    el("h2", {}, mod.title),
    el("p", { class: "goal" }, mod.goal),
    el("div", { class: "done" }, el("h3", {}, "Done when"), el("ul", {}, mod.done_when.map((d) => el("li", {}, inline(d))))),
    el("nav", { class: "jump", "aria-label": "On this page" }, sections.map(([id, label]) => el("a", { href: `#${mod.id}`, "data-jump": id }, label))),
    section("watch", "Watch", el("div", { class: "stack" }, mod.videos.map(videoCard))),
    section("read", sections[1][1], ...readContent),
    section("concepts", "Concepts", el("div", { class: "stack" }, mod.concepts.map(conceptCard))),
    section("steps", "Steps", el("ol", { class: "steps" }, mod.steps.map((s) => el("li", {}, el("p", { class: "do" }, inline(s.do)), el("p", { class: "expect" }, el("b", {}, "You should see"), inline(s.expect)))))),
    section("files", "Files", el("div", { class: "stack" }, mod.files_to_fill.map(fileCard))),
    section("notebook", "Ask the notebook", el("p", {}, "Put these questions to your own notebook of sources, and check its answers against the readings above."), el("ul", { class: "notebook" }, mod.ask_notebook.map((q) => el("li", {}, q)))),
  );
  // The jump links keep the lesson hash and scroll to a section, so the address stays shareable.
  root.querySelectorAll("[data-jump]").forEach((a) =>
    a.addEventListener("click", (event) => {
      event.preventDefault();
      document.getElementById(a.dataset.jump)?.scrollIntoView();
    }),
  );
  document.title = `${mod.id} ${mod.title} \u00b7 STM32U5 Learning Guide`;
}

async function fetchJson(path) {
  const response = await fetch(path);
  if (!response.ok) throw new Error(`${path}: ${response.status}`);
  return response.json();
}

async function show(entries, id) {
  const entry = entries.find((e) => e.id === id) || entries[0];
  tabs.querySelectorAll("a").forEach((a) => {
    if (a.dataset.id === entry.id) a.setAttribute("aria-current", "page");
    else a.removeAttribute("aria-current");
  });
  try {
    renderModule(await fetchJson(`modules/${entry.file}`));
  } catch (error) {
    root.replaceChildren(el("p", { class: "notice" }, `The lesson could not be loaded (${error.message}).`));
  }
}

async function start() {
  try {
    const { modules } = await fetchJson("modules/index.json");
    tabs.replaceChildren(...modules.map((m) => el("a", { href: `#${m.id}`, "data-id": m.id }, m.id)));
    const go = () => show(modules, location.hash.slice(1));
    window.addEventListener("hashchange", go);
    go();
  } catch (error) {
    root.replaceChildren(el("p", { class: "notice" }, `The guide could not be loaded (${error.message}).`));
  }
}

start();
startProgress();
