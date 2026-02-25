(function () {
  const root = document.querySelector("[data-slider]");
  if (!root) return;

  const imgs = Array.from(root.querySelectorAll(".slider__img"));
  const prev = root.querySelector("[data-prev]");
  const next = root.querySelector("[data-next]");

  let idx = 0;
  let timer = null;

  function show(i) {
    imgs.forEach((img, k) => img.classList.toggle("is-active", k === i));
  }

  function go(step) {
    idx = (idx + step + imgs.length) % imgs.length;
    show(idx);
  }

  function start() {
    stop();
    timer = setInterval(() => go(1), 3000);
  }

  function stop() {
    if (timer) clearInterval(timer);
    timer = null;
  }

  prev?.addEventListener("click", () => { go(-1); start(); });
  next?.addEventListener("click", () => { go(1); start(); });

  root.addEventListener("mouseenter", stop);
  root.addEventListener("mouseleave", start);

  show(idx);
  start();
})();
