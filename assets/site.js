/* Chat! website script: the word-box demo and the video's pause button. No libraries.
   Without this script the page still works: the demo shows the finished message. */
(() => {
  "use strict";
  const lessMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const wait = (ms) => (lessMotion.matches ? 120 : ms);

  // Intro video: a Pause/Play button instead of the browser controls. Paused when the visitor asks for less motion.
  for (const frame of document.querySelectorAll(".frame")) {
    const video = frame.querySelector("video");
    const button = frame.querySelector(".vid-toggle");
    if (!video || !button) continue;
    const label = () => { button.textContent = video.paused ? "Play" : "Pause"; };
    video.controls = false;
    button.hidden = false;
    button.addEventListener("click", () => (video.paused ? video.play() : video.pause()));
    video.addEventListener("play", label);
    video.addEventListener("pause", label);
    // Save data: no autoplay when the visitor asks for less motion or for less data use.
    if (lessMotion.matches || (navigator.connection && navigator.connection.saveData)) video.pause();
    label();
  }

  const demo = document.getElementById("demo");
  if (demo) wordBoxes(demo);

  // The demo: the visitor builds the Spanish message one word at a time, as in the keyboard.
  function wordBoxes(root) {
    const steps = JSON.parse(root.dataset.steps);
    const finished = root.dataset.done;
    const $ = (sel) => root.querySelector(sel);
    const bar = $(".bar-text"), boxes = $(".boxes"), send = $(".send"), status = $(".demo-status");
    const draft = $(".draft"), sent = $(".sent"), reply = $(".reply"), streak = $(".streak-pop"), again = $(".again");
    const english = [...root.querySelectorAll(".en")];
    let step = 0;
    let words = [];
    let busy = false;
    const face = cat($(".demo-cat"));

    function show(moveFocus) {
      english.forEach((el, i) => {
        el.classList.toggle("now", i === step);
        el.classList.toggle("done", i < step);
      });
      boxes.replaceChildren();
      boxes.hidden = step >= steps.length;
      if (boxes.hidden) return;
      boxes.setAttribute("aria-label", `Pick the Spanish for "${steps[step].en}"`);
      for (const word of steps[step].boxes) {
        const box = document.createElement("button");
        box.type = "button";
        box.className = "box";
        box.lang = "es";
        box.textContent = word;
        box.addEventListener("click", () => pick(box, word));
        boxes.append(box);
      }
      if (moveFocus) boxes.firstElementChild.focus();
    }

    function pick(box, word) {
      if (busy) return;
      const now = steps[step];
      if (word !== now.right) {
        box.classList.remove("is-wrong");
        void box.offsetWidth; // restart the shake
        box.classList.add("is-wrong");
        status.textContent = `Not "${word}". Try again.`;
        face("oops", 900);
        setTimeout(() => box.classList.remove("is-wrong"), wait(700));
        return;
      }
      busy = true;
      face("happy", 700);
      box.classList.add("is-right");
      status.textContent = `Right: "${now.en}" is "${word}".`;
      setTimeout(() => {
        const hadFocus = boxes.contains(document.activeElement);
        busy = false;
        words.push(word);
        step += 1;
        bar.textContent = step === steps.length ? finished : words.join(" ");
        show(hadFocus && step < steps.length);
        if (step === steps.length) {
          send.disabled = false;
          status.textContent = "Done. Now tap Send.";
          if (hadFocus) send.focus();
        }
      }, wait(380));
    }

    send.addEventListener("click", () => {
      send.disabled = true;
      root.classList.add("is-sent");
      sent.textContent = bar.textContent;
      sent.hidden = false;
      draft.hidden = true;
      bar.textContent = "";
      status.textContent = "Sent.";
      const hadFocus = document.activeElement === send;
      again.hidden = false;
      if (hadFocus) again.focus(); // Send is now off, so keep keyboard focus in the demo
      face("happy");
      setTimeout(() => {
        reply.hidden = false;
        streak.hidden = false;
        status.textContent = "Your friend wrote back: ¡Genial! (Great!)";
      }, wait(700));
    });

    again.addEventListener("click", () => {
      start();
      boxes.firstElementChild.focus();
    });

    function start() {
      step = 0;
      words = [];
      busy = false;
      root.classList.remove("is-sent");
      bar.textContent = "";
      draft.hidden = false;
      sent.hidden = true;
      reply.hidden = true;
      streak.hidden = true;
      again.hidden = true;
      send.disabled = true;
      status.textContent = "";
      face("wave");
      show(false);
    }

    start();
  }

  // The cat beside the demo reacts like the app: shocked at a wrong box, happy at a right one.
  // Returns face(pose, ms): show a pose, and after ms (if given) go back to the resting pose.
  function cat(img) {
    if (!img || !img.dataset.poses) return () => {};
    const poses = JSON.parse(img.dataset.poses);
    for (const src of Object.values(poses)) new Image().src = src; // load every pose now, so a swap does not flicker
    let timer = 0;
    return (pose, ms) => {
      clearTimeout(timer);
      img.src = poses[pose];
      img.classList.remove("bump");
      void img.offsetWidth;
      img.classList.add("bump");
      if (ms) timer = setTimeout(() => { img.src = poses.rest; img.classList.remove("bump"); }, wait(ms));
    };
  }
})();
