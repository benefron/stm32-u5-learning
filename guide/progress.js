// The learner's tick, comment and answer on each step, saved with the artifact's `db` capability.
// Collection `progress`, one record per step, id "<lesson>.s<step number>":
// {done, comment, answer, updated_at}. Loaded before app.js, which calls the three functions below.
"use strict";

const SAVE_DELAY_MS = 800;
const LOAD_TIMEOUT_MS = 10000;

const records = new Map(); // step id -> {done, comment, answer}
const timers = new Map(); // step id -> pending save timer
const writes = new Map(); // step id -> last write, so one document has one write at a time
const problems = new Map(); // step id -> message about a failed save
let collection = null;
let loaded = false; // nothing can be typed or saved before the first answer from the store
let unavailable = "";

/** The controls under one step. `answer` is the module's {label, kind, unit} or undefined. */
function progressControls(stepId, answer) {
  const box = el("div", { class: "progress", "data-step": stepId });
  if (answer) {
    const label = answer.unit ? `${answer.label} (${answer.unit})` : answer.label;
    const input =
      answer.kind === "number"
        ? el("input", { type: "number", step: "any", "data-field": "answer" })
        : el("textarea", { rows: "2", "data-field": "answer" });
    box.append(el("label", {}, el("span", {}, label), input));
  }
  box.append(
    el("label", {}, el("span", {}, "Comment"), el("textarea", { rows: "1", "data-field": "comment" })),
    el("label", { class: "tick" }, el("input", { type: "checkbox", "data-field": "done" }), "done"),
    el("p", { class: "status", role: "status" }),
  );
  box.addEventListener("input", (event) => edit(stepId, event.target));
  return box;
}

/** Put the saved values and messages into every control under `parent`. */
function fillProgress(parent) {
  parent.querySelectorAll(".progress").forEach((box) => {
    const id = box.dataset.step;
    const record = records.get(id) || {};
    box.querySelectorAll("[data-field]").forEach((input) => {
      input.disabled = !loaded;
      // Never overwrite the field being typed in, or one with a save still waiting.
      if (input === document.activeElement || timers.has(id)) return;
      if (input.type === "checkbox") input.checked = Boolean(record.done);
      else input.value = String(record[input.dataset.field] ?? "");
    });
    box.querySelector(".status").textContent = unavailable || problems.get(id) || "";
  });
}

function edit(stepId, input) {
  const record = { done: false, comment: "", answer: "", ...records.get(stepId) };
  record[input.dataset.field] = input.type === "checkbox" ? input.checked : input.value;
  records.set(stepId, record);
  clearTimeout(timers.get(stepId));
  timers.set(stepId, setTimeout(() => save(stepId), SAVE_DELAY_MS));
}

function save(stepId) {
  clearTimeout(timers.get(stepId));
  timers.delete(stepId);
  const data = { ...records.get(stepId), updated_at: new Date().toISOString() };
  const previous = writes.get(stepId) || Promise.resolve();
  const next = previous
    .then(() => collection.doc(stepId).set(data))
    .then(() => problems.delete(stepId))
    .catch((error) => problems.set(stepId, `Not saved (${error.code || error.message}). Change the step again to retry.`))
    .then(() => fillProgress(document));
  writes.set(stepId, next);
}

function cannotSave(message) {
  unavailable = message;
  fillProgress(document);
}

async function startProgress() {
  const slow = setTimeout(() => cannotSave("Your saved notes cannot be reached yet."), LOAD_TIMEOUT_MS);
  const db = window.claude ? await window.claude.use("db") : null;
  if (!db) {
    clearTimeout(slow);
    cannotSave("Saving is not available in this view.");
    return;
  }
  collection = db.collection("progress");
  collection.onSnapshot(
    (snapshot) => {
      if (snapshot.metadata.fromCache && !loaded) return;
      clearTimeout(slow);
      loaded = true;
      unavailable = "";
      for (const doc of snapshot.docs) {
        if (!timers.has(doc.id)) records.set(doc.id, { ...doc.data() });
      }
      fillProgress(document);
    },
    (error) => {
      clearTimeout(slow);
      loaded = false;
      cannotSave(`Saving stopped working (${error.code}). Reload the page.`);
    },
  );
}

// Save what is still waiting when the page is hidden or closed.
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden") [...timers.keys()].forEach(save);
});
