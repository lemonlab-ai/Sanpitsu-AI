const $ = (id) => document.getElementById(id),
  dialog = $("dialog"),
  tabs = [...document.querySelectorAll("#modes button")];
let at = 26;
function view(a, m, n = -1) {
  if (m !== 3)
    return '<img loading="lazy" alt="' + a.c + '" src="' + a.pics[m] + '">';
  return (
    '<svg viewBox="0 0 256 256"><g transform="' +
    a.tf +
    '">' +
    a.paths
      .map(
        (d, i) =>
          '<path d="' +
          d +
          '" ' +
          (i === n
            ? 'fill="#b33e27"'
            : n >= 0 && i > n
              ? 'opacity=".12"'
              : "") +
          "/>",
      )
      .join("") +
    "</g></svg>"
  );
}
let tiles = D.map((a, i) => {
  let b = document.createElement("button");
  b.title = i + 1 + " · " + a.c;
  b.setAttribute("aria-label", b.title);
  b.style.gridColumn = 22 - a.col;
  b.style.gridRow = a.row + 1 + (a.col >= 20 ? 2 : 0);
  b.onclick = () => select(i);
  $("grid").append(b);
  return b;
});
function mode(m) {
  tabs.forEach(
    (b, i) =>
      b.setAttribute("aria-pressed", String(i === m)) ||
      b.classList.toggle("active", i === m),
  );
  tiles.forEach((b, i) => (b.innerHTML = view(D[i], m)));
}
tabs.forEach((b, i) => (b.onclick = () => mode(i)));
mode(2);
$("size").oninput = (e) => {
  let s = e.target.value;
  $("grid").style.width = s + "%";
  $("grid").style.minWidth = 9.2 * s + "px";
};
$("tone").oninput = (e) => ($("grid").style.opacity = e.target.value / 100);
function select(i) {
  at = (i + D.length) % D.length;
  const a = D[at];
  $("title").textContent =
    a.c +
    "　" +
    (at < 10
      ? "題名 " + (at + 1)
      : at < 270
        ? "正文 " + (at - 9)
        : "落款 " + (at - 269));
  $("desc").textContent =
    "右起第 " +
    (a.col + 1) +
    " 欄  ·  第 " +
    (a.row + 1) +
    " 字　｜　" +
    a.method;
  $("proof").innerHTML = tabs
    .map(
      (t, m) =>
        '<figure><div id="v' +
        m +
        '">' +
        view(a, m) +
        "</div><figcaption>" +
        t.textContent +
        "</figcaption></figure>",
    )
    .join("");
  $("steps").replaceChildren();
  for (let n = -1; n < a.paths.length; n++) {
    let b = document.createElement("button");
    b.textContent = n < 0 ? "全部" : n + 1;
    b.classList.toggle("active", n < 0);
    b.onclick = () => {
      $("v3").innerHTML = view(a, 3, n);
      for (let item of $("steps").children)
        item.classList.toggle("active", item === b);
    };
    $("steps").append(b);
  }
  $("dup").hidden = !D.some((d, k) => k !== at && d.c === a.c);
  if (!dialog.open) dialog.showModal();
}
$("dup").onclick = () => {
  for (let k = 1; k < D.length; k++)
    if (D[(at + k) % D.length].c === D[at].c) return select(at + k);
};
$("prev").onclick = () => select(at - 1);
$("next").onclick = () => select(at + 1);
$("exit").onclick = () => dialog.close();
$("open").onclick = () => select(26);
$("begin").onclick = () => select(10);
dialog.onkeydown = (e) => {
  if (e.key === "ArrowLeft") select(at - 1);
  if (e.key === "ArrowRight") select(at + 1);
};
